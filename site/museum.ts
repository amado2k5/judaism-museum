// "Judaism in Time", a museum of Judaism. The engine writes the pages; the form of each stands in templates/ and styles/ (docs/engineering/03-structure.md).
import { museumOf } from '#engine/site/design/layout.ts';
import { home } from './templates/home.ts';
import { list, names } from './templates/lists.ts';
import { record } from './templates/record.ts';
import { shell } from './templates/shell.ts';

export default museumOf({
  site: import.meta.dirname,
  sheet: ['fonts.css', 'colours.css', 'layout.css'],
  firstFonts: ['Gelasio', 'Reddit Sans'],
  themeColour: { dark: '#2A1533', light: '#EFE6F1' },
  lists: {
    practice: { base: '/practices/', title: 'Practices', lede: 'The weekly reading of the Torah, ritual bathing and dietary laws.' },
    feast: { base: '/calendar/', title: 'Calendar', lede: 'The feasts and fasts, and how their days are counted. Communities do not all keep the same days.' },
    passage: { base: '/texts/', title: 'Texts', lede: 'Passages on facing pages: the Hebrew on the right, a named translation on the left.' },
    tradition: { base: '/communities/', title: 'Communities', lede: 'Communities and movements, each by the name that it gives itself. The order is the alphabet and nothing else.' },
    place: { base: '/centres/', title: 'Centres', lede: 'Places where Jews lived and learned, on a map without one middle.' },
    person: { base: '/people/', title: 'People', lede: 'People, with what is known of them and who says so.' },
    object: { base: '/things/', title: 'Things', lede: 'Things that people made for the home, for study and for prayer, and who keeps them now.' },
  },
  names: { base: '/glossary/', title: 'Glossary', lede: 'Every page by name, from A to Z.' },
  nav: ['feast', 'passage', 'tradition', 'place', 'person', 'object'],
  shell, record, list, namesPage: names, home,
});
