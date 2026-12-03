import {
    createComponent,
    createIntegration,
    RuntimeContext,
    RuntimeEnvironment,
} from '@gitbook/runtime';

/**
 * GitBook custom block that embeds a code-walkthrough lesson.
 *
 * This code runs on GitBook's backend and only describes the block (ContentKit).
 * The player itself runs in a <webframe>: an iframe pointing at code-walkthrough's
 * embed.html, hosted wherever the "Player URL" setting says.
 */

type AccountConfiguration = { player_url?: string };
type Context = RuntimeContext<RuntimeEnvironment<AccountConfiguration>>;

/** Stored in the page, so every reader sees the same lesson. */
type Props = {
    /** https URL of a lesson.md, anywhere (for example raw.githubusercontent.com). */
    url?: string;
    /** Blocks made before the URL field: a lesson id in the player's own lessons/ folder. */
    lesson?: string;
    /** Audio language for multilingual lessons; empty = the reader's browser language. */
    language?: string;
};

/** Values of the editor-only fields. */
type State = {
    url: string;
    language: string;
};

type Action = { action: 'url.change' } | { action: 'language.change' };

const LESSON_ID = /^[a-z0-9][a-z0-9_-]*$/i;
const LANGUAGE = /^[a-z]{2,3}(-[a-z0-9]{2,8})?$/i;

/** Rough size of the stacked player at GitBook's content width; embed.html reports the real height. */
const INITIAL_ASPECT_RATIO = 0.65;

function playerBase(context: Context): string | null {
    const raw = context.environment.installation?.configuration?.player_url?.trim();
    if (!raw) return null;
    try {
        const url = new URL(raw);
        if (url.protocol !== 'https:' && url.protocol !== 'http:') return null;
        // A link to index.html or embed.html also works: use its folder.
        url.pathname = url.pathname.replace(/[^/]*\.html$/, '');
        if (!url.pathname.endsWith('/')) url.pathname += '/';
        url.search = '';
        url.hash = '';
        return url.toString();
    } catch {
        return null;
    }
}

/**
 * A lesson.md URL the player accepts: https (embed.html refuses anything else).
 * A folder URL gets lesson.md appended, as the player does.
 */
function lessonUrl(value: string | undefined): string | null {
    try {
        const url = new URL((value ?? '').trim());
        if (url.protocol !== 'https:') return null;
        if (url.pathname.endsWith('/')) url.pathname += 'lesson.md';
        return url.toString();
    } catch {
        return null;
    }
}

/** The lesson.md this block plays: its URL, or for an older block its lesson id on the player's host. */
function blockLessonUrl(base: string | null, props: Props): string | null {
    if (props.url) return lessonUrl(props.url);
    if (base && props.lesson && LESSON_ID.test(props.lesson)) return new URL(`lessons/${props.lesson}/lesson.md`, base).toString();
    return null;
}

function embedUrl(base: string, props: Props, theme: 'light' | 'dark'): string {
    const url = new URL('embed.html', base);
    const src = props.url ? lessonUrl(props.url) : null;
    if (src) url.searchParams.set('src', src);
    else url.searchParams.set('lesson', props.lesson ?? '');
    if (props.language) url.searchParams.set('lang', props.language);
    url.searchParams.set('theme', theme);
    return url.toString();
}

/**
 * Props from a pasted link: a lesson.md (https, ending in .md), or a player link
 * embed.html?src=<url>&lang=y, embed.html?lesson=x&lang=y or index.html#x.
 */
function parsePastedLink(link: string): Props | null {
    let url: URL;
    try {
        url = new URL(link);
    } catch {
        return null;
    }
    const lang = url.searchParams.get('lang') ?? '';
    const language = LANGUAGE.test(lang) ? lang : '';
    if (url.protocol === 'https:' && url.pathname.endsWith('.md')) return { url: url.toString(), language: '' };
    const src = lessonUrl(url.searchParams.get('src') ?? '');
    if (src) return { url: src, language };
    const lesson = url.searchParams.get('lesson') ?? url.hash.slice(1);
    if (!LESSON_ID.test(lesson)) return null;
    return { lesson, language };
}

/** Looks like a lesson: front matter or a `# <step-id>` heading. Keeps a pasted README.md a link. */
function looksLikeLesson(text: string): boolean {
    return /^\uFEFF?---[ \t]*\r?\n/.test(text) || /^# [A-Za-z0-9._-]+\s*$/m.test(text);
}

async function fetchText(url: string): Promise<string | null> {
    try {
        const res = await fetch(url);
        return res.ok ? await res.text() : null;
    } catch {
        return null;
    }
}

/**
 * `languages` from a lesson.md's front matter: `languages: [nl, en]` or a
 * `- nl` list under `languages:`. Only this key is needed here, so this is not
 * a YAML parser; the player has the full one.
 */
function frontMatterLanguages(text: string): string[] {
    const lines = text.replace(/\r/g, '').split('\n');
    if (lines[0]?.trimEnd() !== '---') return [];
    const end = lines.findIndex((l, i) => i > 0 && /^(---|\.\.\.)\s*$/.test(l));
    const front = lines.slice(1, end < 0 ? 0 : end);
    const at = front.findIndex((l) => /^languages\s*:/.test(l));
    if (at < 0) return [];
    const unquote = (s: string) => s.trim().replace(/^(["'])(.*)\1$/, '$2');
    const rest = front[at].replace(/^languages\s*:/, '').replace(/\s+#.*$/, '').trim();
    let values: string[] = [];
    if (rest.startsWith('[')) {
        values = rest.replace(/^\[|\]$/g, '').split(',').map(unquote);
    } else if (!rest) {
        for (const line of front.slice(at + 1)) {
            const item = /^\s*-\s+(.*?)\s*(#.*)?$/.exec(line);
            if (!item) break;
            values.push(unquote(item[1]));
        }
    }
    return values.filter((l) => LANGUAGE.test(l));
}

/** null when the lesson could not be loaded. */
async function loadLanguages(url: string): Promise<string[] | null> {
    const text = await fetchText(url);
    return text === null ? null : frontMatterLanguages(text);
}

const walkthroughBlock = createComponent<Props, State, Action, Context>({
    componentId: 'walkthrough',

    initialState: (props, _renderContext, context) => ({
        url: blockLessonUrl(playerBase(context), props) ?? props.url ?? '',
        language: props.language ?? '',
    }),

    async action(element, action, context) {
        switch (action.action) {
            case '@link.unfurl': {
                const props = parsePastedLink(action.url);
                if (!props) return undefined;
                // A pasted .md link is only a lesson if it looks like one.
                if (props.url) {
                    const text = await fetchText(props.url);
                    if (text === null || !looksLikeLesson(text)) return undefined;
                }
                const url = blockLessonUrl(playerBase(context), props) ?? '';
                return { props, state: { url, language: props.language ?? '' } };
            }
            case 'url.change': {
                // Another lesson may not have the same languages: back to automatic.
                const typed = (element.state.url ?? '').trim();
                const url = lessonUrl(typed);
                if (!url) {
                    // Invalid: keep what the block shows; the editor sees the message below the field.
                    return { props: element.props, state: { ...element.state, url: typed } };
                }
                return { props: { url, language: '' }, state: { url, language: '' } };
            }
            case 'language.change': {
                const language = LANGUAGE.test(element.state.language) ? element.state.language : '';
                return {
                    props: { ...element.props, language },
                    state: { ...element.state, language },
                };
            }
        }
        return undefined;
    },

    async render(element, context) {
        const base = playerBase(context);
        if (!base) {
            return (
                <block>
                    <markdown content="**Code walkthrough:** set the *Player URL* in this integration's settings (Integrations → Code Walkthrough)." />
                </block>
            );
        }

        const { props, state } = element;
        const src = blockLessonUrl(base, props);
        const editable = element.context.type === 'document' && element.context.editable;

        const frame = src ? (
            <webframe
                source={{ url: embedUrl(base, props, element.context.theme) }}
                aspectRatio={INITIAL_ASPECT_RATIO}
            />
        ) : null;

        // Readers only see the player.
        if (!editable) {
            return <block>{frame ?? <markdown content="_No lesson selected._" />}</block>;
        }

        // Editors also get the URL field (and the audio language) above it.
        const languages = src ? await loadLanguages(src) : [];
        const typed = (state.url ?? '').trim();
        const message = typed && !lessonUrl(typed)
            ? `\`${typed}\` is not an https address. Paste the https URL of a lesson.md.`
            : src && languages === null
              ? `Could not load \`${src}\`. Check the address; the host must allow other sites to read it (CORS), as raw.githubusercontent.com does.`
              : !src
                ? 'Paste the https URL of a lesson.md, for example `https://raw.githubusercontent.com/<user>/<repo>/main/lessons/<id>/lesson.md`, and press **Show lesson**.'
                : null;

        const controls = [
            <input
                label="Lesson URL"
                element={<textinput state="url" initialValue={src ?? props.url ?? ''} placeholder="https://…/lesson.md" />}
            />,
            <button label="Show lesson" onPress={{ action: 'url.change' }} />,
            ...(languages && languages.length > 1
                ? [
                      <input
                          label="Audio"
                          element={
                              <select
                                  state="language"
                                  initialValue={props.language ?? ''}
                                  options={[
                                      { id: '', label: "Reader's language" },
                                      ...languages.map((l) => ({ id: l, label: l.toUpperCase() })),
                                  ]}
                                  onValueChange={{ action: 'language.change' }}
                              />
                          }
                      />,
                  ]
                : []),
        ];

        return (
            <block>
                <vstack>
                    <hstack>{controls}</hstack>
                    {message ? <markdown content={message} /> : null}
                    {frame}
                </vstack>
            </block>
        );
    },
});

export default createIntegration<Context>({
    components: [walkthroughBlock],
});
