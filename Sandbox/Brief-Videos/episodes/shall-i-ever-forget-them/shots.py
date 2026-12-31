from briefvideo import *

SERIES = 'Shall I Ever Forget Them?'
AUDIO = 'Sandbox/Brief-Videos/episodes/shall-i-ever-forget-them/audio/shall-i-ever-forget-them.mp3'
DURATION = 418.0
END_NOTE = 'Credits are in the description · sources are in the reference document'

map_region(-115, 40, -8, 72, 12600)
CITY.update({
    'Barbados': (-59.55, 13.18), 'England': (-0.1, 51.5), 'Pennsylvania': (-75.15, 39.95),
    'Pennsylvania, 1732': (-75.15, 39.95), 'Philadelphia': (-75.15, 39.95), 'Burlington': (-74.85, 40.08),
})
DARK = (26, 24, 22)
PAPER, PRINT = (222, 211, 186), (38, 30, 23)
_PAGES = {}


def CARD(text, src, width=1200):
    return QUOTECARD(text, src, bg=DARK, width=width)


def PAGE(name, spans, cap, start=0.0, view=None, lit=False):
    """A page of Benjamin's book on a paper tone. spans: (top, bottom, seconds in), as fractions
    of the page's height; each passage is lit from that moment and the rest is dimmed.
    lit: the whole page stays lit, and the view moves from view[0] to view[1]."""
    def fn(tl, dur):
        if name not in _PAGES:
            g = img(name).convert('L')
            _PAGES[name] = Image.merge('RGB', [g.point(lambda v, a=PRINT[k], b=PAPER[k]: int(a + (b - a) * v / 255)) for k in range(3)])
        src = _PAGES[name]; sw, sh = src.size; ch = sw * H / W
        v0, v1 = view or (((spans[0][0] + spans[-1][1]) / 2,) * 2)
        cy = lerp(v0, v1, ease(tl / dur)) * sh
        top = min(max(cy - ch / 2, 0), sh - ch); z = H / ch
        fr = src.resize((W, H), Image.LANCZOS, box=(0, top, sw, top + ch))
        if lit:
            return caption(fr, cap, tl, dur)
        mask = Image.new('L', (W, H), 0); d = ImageDraw.Draw(mask)
        for a, b, at in spans:
            v = int(255 * ease((tl - at) / 0.9))
            if v:
                d.rectangle((0, (a * sh - top) * z, W, (b * sh - top) * z), fill=v)
        mask = mask.filter(ImageFilter.GaussianBlur(10))
        dim = Image.blend(fr, Image.new('RGB', (W, H), (16, 13, 10)), 0.62 * ease((tl - start) / 0.9))
        return caption(Image.composite(fr, dim, mask), cap, tl, dur)
    return fn


BOOK = 'Benjamin’s book, All Slave-Keepers…, printed at Philadelphia · 1737'
ISLAND = 'Detail · Barbados · painted by Isaac Sailmaker · late 1600s'
AKAN = 'Head by an Akan artist · Ghana · '

timeline([
    (0.0, OPENING(IMG('sail-wide.jpg', '', key='island'), 'Shall I Ever Forget Them?', 'Benjamin Lay, from Barbados to Pennsylvania')),
    (4.3, NAME([('Benjamin and Sarah Lay', 0)], sub='shopkeepers in Barbados, about 1718')),
    (6.95, PLACES(['Barbados'], (((-55, 25), 62), ((-61, 15.5), 24)), notes=[('Caribbean Sea', (-68, 15)), ('Atlantic Ocean', (-53, 20))])),
    (9.4, IMG('sail-mill.jpg', 'A sugar mill, with people at work · ' + ISLAND, key='mill')),
    (12.4, IMG('market.jpg', 'A West Indian market · Dominica · about 1780 · Agostino Brunias, who painted for the colonists', key='market')),
    (23.35, IMG('market-2.jpg', 'A West Indian market · St. Vincent · about 1780 · Agostino Brunias', key='talk')),
    (29.45, IMG('bridgetown.jpg', 'Bridgetown, Barbados · Samuel Copen · 1695', key='town')),
    (35.65, PAGE('lay-p36.jpg', [(.545, .634, 0.4)], BOOK)),
    (38.9, PAGE('lay-p33.jpg', [(.868, .955, 2.9)], BOOK)),
    (46.8, IMG('bridgetown.jpg', 'Houses of Bridgetown, Barbados · 1695', key='street')),
    (51.6, IMG('akan-4.jpg', AKAN + '18th century', fit=(1.0, 1.06, 0.5))),
    (60.5, IMG('third-haven.jpg', 'A Quaker meeting house · Easton, Maryland · built from 1682', key='haven')),
    (68.8, IMG('sail-boat.jpg', 'Two Black men row a white man · ' + ISLAND, key='boat')),
    (72.7, NAME([('Sarah Lay', 0)], sub='a Quaker minister · we know of no picture of her')),
    (74.9, IMG('sail-houses.jpg', ISLAND, key='houses')),
    (84.2, CARD('What’s here to do?', 'Sarah Lay, as Benjamin tells it')),
    (87.2, IMG('sail-fields.jpg', ISLAND, key='fields')),
    (93.1, PAGE('lay-p38.jpg', [(.441, .53, 3.9)], BOOK)),
    (103.5, IMG('bread.jpg', 'Bread · Luis Meléndez · about 1772', key='bread')),
    (108.5, PAGE('lay-p40.jpg', [(.09, .149, 3.6)], BOOK)),
    (118.2, IMG('akan-1.jpg', AKAN + '17th to mid-18th century', fit=(1.0, 1.06, 0.5))),
    (123.6, IMG('akan-2.jpg', 'A man · ' + AKAN + 'perhaps 17th century', fit=(1.0, 1.06, 0.5))),
    (126.0, IMG('akan-3.jpg', 'A woman · ' + AKAN + 'perhaps 17th century', fit=(1.0, 1.06, 0.5))),
    (128.5, PAGE('lay-p37.jpg', [(.684, .743, 3.6)], BOOK)),
    (134.55, IMG('sail-ship.jpg', ISLAND, key='ship')),
    (137.2, ROUTE(['Barbados', 'England', 'Pennsylvania, 1732'], (((-38, 34.5), 118), ((-38, 34.5), 112)), start=0.2, leg=3.3)),
    (146.0, IMG('philadelphia-prospect.jpg', 'Philadelphia · after a view by George Heap, 1750s', key='phila')),
    (149.0, IMG('merion-raised.jpg', 'The raised benches at the front, where ministers sat · Merion, Pennsylvania', key='raised')),
    (151.4, IMG('merion.jpg', 'Merion Meeting House, near Philadelphia · begun about 1695', key='merion')),
    (155.3, IMG('merion-benches.jpg', 'Merion Meeting House', key='benches')),
    (163.1, IMG('buckingham-door.jpg', 'Door of a Quaker meeting house · Buckingham, Pennsylvania · 1768', key='door')),
    (169.2, IMG('lay-painting.jpg', 'A cave, as painted behind Benjamin in his portrait · 1750s', key='cave')),
    (173.2, IMG('wheel.jpg', 'Spinning wheel for flax · New York · 18th century', key='wheel')),
    (176.6, IMG('lay-painting.jpg', 'Fruit and vegetables at Benjamin’s feet, in his portrait · 1750s', key='basket')),
    (180.8, NAME([('Sarah Lay', 0)], sub='died in or before 1736')),
    (183.1, PAGE('lay-p38.jpg', [(.112, .232, 0.5)], BOOK)),
    (191.3, PAGE('lay-title.jpg', [], 'His book · Philadelphia · 1737', view=(0.15, 0.18), lit=True)),
    (193.9, PAGE('lay-p10.jpg', [(.8, .921, 6.6)], BOOK)),
    (206.2, PLACES(['Philadelphia', 'Burlington'], (((-73.5, 40.3), 9), ((-74.4, 40.1), 4.2)), below=('Philadelphia',), label_at={'Burlington': 1.0}, notes=[('Pennsylvania', (-76.0, 40.5)), ('New Jersey', (-74.35, 40.3))])),
    (213.4, IMG('burlington.jpg', 'The Quaker meeting house at Burlington · from an old picture, printed 1887', key='burl')),
    (215.7, IMG('buckingham-door.jpg', 'Door of a Quaker meeting house · Buckingham, Pennsylvania · 1768', key='door-2')),
    (222.9, IMG('burlington.jpg', 'The Quaker meeting house at Burlington · from an old picture, printed 1887', key='burl-2')),
    (230.2, NAME([('One old account', 0)], sub='printed in 1815 · others tell it differently')),
    (232.7, IMG('lay-painting.jpg', 'A plain coat · from Benjamin’s portrait · 1750s', key='coat')),
    (237.0, IMG('flushing.jpg', 'A Quaker meeting house · Flushing, New York · begun 1694', key='flushing')),
    (241.5, IMG('red-coat.jpg', 'A soldier’s coat · 1775–83', key='red')),
    (244.2, IMG('sword.jpg', 'A sword · English · about 1720–60', key='hilt')),
    (249.3, IMG('third-haven.jpg', 'A Quaker meeting house · Easton, Maryland · built from 1682', key='haven-2')),
    (253.4, IMG('sword.jpg', 'A sword · English · about 1720–60', key='blade')),
    (257.7, IMG('merion-raised.jpg', 'Merion Meeting House, near Philadelphia', key='raised-2')),
    (264.5, PAGE('lay-title.jpg', [], 'His book · Philadelphia · 1737', view=(0.15, 0.4), lit=True)),
    (272.9, IMG('philadelphia-1752.jpg', 'Philadelphia and the country round it · Nicholas Scull and George Heap · 1752', key='roads')),
    (276.8, IMG('old-swedes.jpg', 'Old Swedes Church, Philadelphia · finished 1700 · photographed about 1900', key='swedes')),
    (283.7, PAGE('lay-title.jpg', [], 'His book · Philadelphia · 1737', view=(0.68, 0.8), lit=True)),
    (287.1, IMG('philadelphia-1752.jpg', 'Philadelphia and the country round it · 1752', key='roads-2')),
    (289.95, IMG('peaches.jpg', 'Peaches and grapes · John A. Woodside, Philadelphia · about 1825', key='peaches')),
    (296.4, IMG('spelling-book.jpg', 'A child’s spelling book · “Esther Copp, Her Book” · 1767', key='spelling')),
    (300.2, IMG('teapot.jpg', 'Silver teapot · Joseph Richardson, Philadelphia · about 1740', key='teapot')),
    (303.0, IMG('sugar-bowl.jpg', 'Silver sugar bowl · John Bayly, Philadelphia · about 1765', key='sugar')),
    (305.9, CARD('Dost thou keep slaves in thy house?', 'Benjamin Lay, as Benjamin Rush tells it')),
    (310.8, CARD('Then I will not partake with thee of the fruits of thy unrighteousness.', 'Benjamin Lay, as Benjamin Rush tells it')),
    (315.4, IMG('buckingham-snow.jpg', 'Quaker meeting house · Buckingham, Pennsylvania · 1768', key='snow')),
    (321.8, IMG('buckingham-woods.jpg', 'Snow in the woods by the meeting house · Buckingham, Pennsylvania', key='woods')),
    (325.7, CARD('…but you do not feel for the poor slaves in your fields, who go all winter half clad.', 'Benjamin Lay, as an old story tells it')),
    (334.8, IMG('armchair.jpg', 'Armchair · Pennsylvania · 1740–80', key='chair')),
    (343.0, IMG('merion-benches.jpg', 'Merion Meeting House', key='benches-2')),
    (347.2, IMG('armchair.jpg', 'Armchair · Pennsylvania · 1740–80', key='chair-2')),
    (350.9, CARD('I can now die in peace.', 'Benjamin Lay, as the story goes', width=900)),
    (354.2, IMG('merion-graves.jpg', 'A Quaker burial ground · Merion, Pennsylvania', key='graves')),
    (358.2, NAME([('1758', 2.4), ('Members may not buy or sell people', 3.0)], sub='the Quakers of the Philadelphia Yearly Meeting')),
    (365.9, IMG('absalom-jones.jpg', 'Absalom Jones · enslaved in Philadelphia until 1784 · painted in 1810', fit=(1.0, 1.05, 0.5))),
    (370.9, NAME([('1776', 2.6), ('Members must free the people they own', 3.1)], sub='the Quakers of the Philadelphia Yearly Meeting')),
    (376.6, IMG('merion-lane.jpg', 'The lane at Merion Meeting House', key='lane')),
    (381.5, IMG('philadelphia-prospect.jpg', 'Philadelphia · after a view by George Heap, 1750s', key='phila-2')),
    (388.6, IMG('rush.jpg', 'Benjamin Rush', fit=(1.0, 1.05, 0.5))),
    (395.4, IMG('philadelphia-prospect.jpg', 'Philadelphia · after a view by George Heap, 1750s', key='phila-3')),
    (402.4, IMG('lay-print.jpg', 'Benjamin Lay · print by Henry Dawkins, after William Williams · about 1760', fit=(1.0, 1.03, 0.5))),
    (408.0, IMG('lay-painting.jpg', 'Benjamin Lay · painted by William Williams · about 1750–58', key='face')),
    (413.0, END),
], DURATION)
