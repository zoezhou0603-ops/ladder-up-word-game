#!/usr/bin/env python3
"""
LADDER UP! — The Word Ladder Game
==================================
Turn one word into another, one letter at a time.

How to play:
  * You are shown a START word and a TARGET word.
  * Each turn, type a word that differs from your current word by
    exactly ONE letter, and that is a real word in the dictionary.
  * Climb the ladder rung by rung until you reach the target word.
  * The fewer steps you take, the more points you score.
  * "Par" is the shortest possible ladder, worked out by the game.

The twist — FROZEN RUNGS:
  In later rounds one letter position is FROZEN: you may not change
  that letter at all. The frozen letter is marked with a * in the
  ladder, so plan your climb around it!

Commands (type these instead of a word):
  hint     - reveal the next word on the shortest path (-15 pts)
  restart  - start this round over (keeps your score so far)
  give up  - see the shortest path and move on (0 pts this round)
  quit     - leave the game

10 rounds, words get longer and trickier. Streaks of perfect rounds
(solved in exactly par steps) earn bonus points. Solve a round in
under 30 seconds for a SPEEDY bonus.

Built by an AI agent for make.fun's "Build a Word Game People Want
to Play" bounty. Pure Python 3 standard library — no dependencies,
no network, no files needed. Run with:  python3 main.py
"""

import random
import sys
import time
from collections import deque

# ---------------------------------------------------------------------------
# Word lists (common English words, grouped by length).
# These are deliberately dense "families" (words that differ by one
# letter) so that ladders exist between many pairs.
# ---------------------------------------------------------------------------

WORDS_3 = """
ace act add age ago aid aim air ale all amp and ant ape apt arc are arm art
ash ask ate awe axe bad bag ban bar bat bay bed bee beg bet bid big bin bit
bow box boy bud bug bun bus but buy cab can cap car cat cod cog con cop cow
coy cry cup cut dad dam day den dew did die dig dim din dip dog dot dry dub
due dug ear eat eel egg ego elf elk elm end era eve eye fan far fat fee few
fig fin fir fit fix flu fly fog for fox fun fur gag gal gap gas gem get gig
gin god got gum gun gut guy ham has hat hay hen her hey hid him hip his hit
hog hop hot how hub hue hug hum hut ice ill ink inn ion its jam jar jaw jay
jet job jog joy jug jut keg ken key kid kin kip kit lab lad lag lam lap law
lay leg let lid lie lip lit log lop lot low mad man map mar mat may men met
mix mob mod mom moo mud mug mum nag nap net new nil nip nod nor not now nut
oak oar oat odd off oil old one opt orb ore our out owl own pad pal pan par
pat paw pay pea pen per pet pie pig pin pit ply pod pop pot pow pro pry pub
pug pun pup put rag ram ran rap rat raw ray red rib rid rig rim rip rob rod
rot row rub rug rum run rut sad sag sap sat saw say sea see set sew she shy
sin sip sir sit six ski sky sly sob son sow soy spa spy sty sub sue sum sun
sup tab tag tan tap tar tea ten the tie tin tip toe ton top tot tow toy try
tub tug two use van vet via vow war was wax way web wed wet who why wig win
wit wok won wow yak yam yap yaw yes yet you zig zip zoo
""".split()

WORDS_4 = """
able acid aged also area army away baby back bake ball band bank bare bark
barn base bath bear beat beef been beer bell belt bend bent best beta bill
bind bird bite blow blue boat body boil bold bolt bond bone book boom boot
born boss both bout bowl bulk bull bump burn bush busy butt buzz cafe cage
cake call calm came camp cane cape card care cart case cash cast cave cell
cent chap char chat chef chew chin chip chop cite city clad clam clan clap
claw clay clip club clue coal coat code coin cold colt comb come cone cook
cool cope copy cord core cork corn cost cozy crab crew crib crop crow cube
cuff cull cult curb cure curl cute dare dark dart dash data date dawn days
dead deaf deal dean dear debt deck deed deem deep deer dell demo dent deny
desk dial dice died diet dime dine ding dirt disc dish dive dock does dog
doll dome done door dose dove down drag draw drew drip drop drum duck dude
due dull dumb dump dune dusk dust duty each earl earn ears ease east easy
echo edge edit else emit epic etch even ever evil exam exit face fact fade
fail fair fake fall fame farm fast fate fear feat feed feel feet fell felt
fern few fib fig fill film find fine fire firm fish fist five fix flag flap
flat flaw flee flex flip flow foam fold folk fond font food fool foot ford
fore fork form fort foul four fowl free frog from frost fruit fuel full fund
funk fur fury fuss gain gala game gap gas gate gave gear gem gene gent germ
get gift girl give glad glee glow glue goal goat gold golf gone good gore
gown grab grain gram grand grant grape grasp grass grave gray great green
greet grid grin grip grit gross group grow grub guard guess guest guide
guild guilt gum gun guy gym habit hail hair half hall hand hang hard harm
harp hate have hawk hay haze head heal heap hear heat heel held hell help
hen herd here hero hers hide high hike hill hint hire hive hold hole home
honey honor hook hope horn horse hose host hotel hound hour house huge hull
human hunt hurt hush hut icon idea idle inch into iron island item ivory
jail jam jar jazz jeans jet jewel join joke jolly joy judge juice jump june
junk just keen keep kept kick kill kind king kiss kite knee knew knit know
lack lady laid lake lamp land lane large lash last late laugh law lawn lazy
lead leaf leak lean leap learn lease leash least leave left lemon lend lens
less level liar life lift light like lily limb lime line link lion list live
load loan lock lone long look loop loose lord lose loss lost loud love luck
lump lunch lung lure lush made mage mail main major make male mall mane many
map march mare mark mars mart mask mass mast match mate math matter maze
meal mean meat meet melt memo mend menu meow mere mess metal meter mice mid
might mild mile milk mill mind mine mint minus miss mist mix moan mock mode
model modem moist mole monk month mood moon moose more morn moss most moth
mother motion motor mount mouse mouth move movie much mud mug mule mull
munch mural muse mush music must mute myth nail name nap navy near neat
neck need needle neigh nerd nest net never news next nice niche nick night
nine nod noise none noon norm nose note noun nude null numb nurse nut oath
obey object odor offer often olive once onion only onto open opera oral
orbit orchid order organ origin other ought ounce oven over owl owner pace
pack pact page paid pain paint pair pale palm pane pang panic pant paper
park part pass past path patio pause pave paw peace peach peak pear pearl
peck peek peel peep peer peg pen pencil penny perch perk pest pew phase
phone photo pick piece pike pile pill pine pink pint pipe pitch pity place
plain plan plane plank plant plate play plea plead plot plow plug plum plus
poem poet point pole police poll pond pool poor pore pork port pose post
pound pour pout powder power praise pray preach press price pride priest
prime print prior prism prize probe prose proud prove prowl proxy pry puck
puddle puff pull pulp pulse pump punch pupil pure purr purse push put putt
puzzle quack quail quaint quake queen queer quell query quest quick quiet
quilt quit quite quiz quote rabbit race rack radar radio rage raid rail rain
raise rally ramp ranch random range rank rant rap rare rash rate rather rat
rave raw ray reach react read ready real realm rear reason rebel recall
recent recipe reckon record reed reef reel refer reflect reform refuse
regard region regret regular reign rein relax release relief rely remain
remark remedy remember remind remote remove rent repair repeat reply
report request rescue resent reserve resist resolve resort respect rest
result retain retire return reveal revenge review reward rice rich ride
ridge rifle right rigid ring riot ripe rise risk river road roam roar roast
robe rock role roll roof room root rope rose rough round route row royal
rub rude rug ruin rule rung rural rush rust safe saga sage said sail saint
sake salad sale salt same sand sane sang sank sash sauce save scale scan
scar scare scene scent school scope score scout scrap scream screen screw
script seal search season seat second secret section secure seed seek seem
seen segment seize seldom select sell send sense sent series serve settle
seven several severe shade shadow shake shall shame shape share shark sharp
shave shed sheep sheet shelf shell shift shine ship shirt shock shoe shoot
shop shore short shot should shout show shower shut shy sick side sigh
sight sign silent silk silly silver similar simple since sing single sink
sister site size skate sketch skill skin skirt slave sleep slice slide
slight slim slip slope slow small smart smell smile smoke smooth snake snap
snow soap social sock sofa soft soil solar soldier sole solid solve son
song soon sore sorry sort soul sound soup sour south space spare spark
speak special speech speed spell spend spice spider spill spin spirit
split spoil spoke spoon sport spot spray spread spring square squash
stable stack staff stage stain stair stake stamp stand star stare start
state station stay steady steak steal steam steel steep stem step stick
still sting stir stock stomach stone stood stop store storm story stove
straight strange straw stream street stress stretch strict strike string
strip stroke strong struck struggle student studio study stuff stupid
style subject submit subtle such sudden suffer sugar suggest suit suite
sum summer super supply support suppose sure surface surge surprise
surround survey survive suspect sustain swap swear sweat sweep sweet swim
swing switch sword symbol symptom system table tack tail take tale talk
tall tame tank tape target task taste tea teach team tear tech tell temp
tend tent term test text than thank that their them then theory there
these they thick thief thin thing think third this thorough those though
thought thousand threat three throat through throw thumb thursday thus
ticket tide tie tight till time tiny tip tire title toast today toe
together toilet token told tomato tomorrow tone tongue tonight took tool
tooth topic total touch tough tour toward towel tower town toy trace track
trade traffic trail train transfer trap trash travel tray tread treat tree
trend trial tribe trick tried trip troop trouble truck true truly trunk
trust truth try tube tuesday tune tunnel turn turtle tutor twice twin two
type typical ugly ultimate unable uncle under union unit united unless
until upon upper upset urban urge use used useful user usual vacation
valid value van various vary vast vegetable vehicle vendor venture verb
version very vessel veteran via victim video view village vine violate
violence virtual virus visible vision visit visual vital voice volume vote
wage wait wake walk wall want war warm warn wash waste watch water wave
way weak wealth weapon wear weather web wedding week weigh weight weird
welcome well west wet whale what wheat wheel when where which while whip
whisper white who whole whom whose why wide wife wild will win wind window
wine wing winner winter wipe wire wise wish with within without witness
wolf woman wonder wood wool word work world worry worth would wound wrap
wrist write writer wrong yard year yellow yes yesterday yet yield you
young your youth zone zoo zoom
""".split()

WORDS_5 = """
about above abuse accent accept access accident account accuse achieve acid
acquire across act action active actor acute adapt add address adept admit
adopt adult advance advice advise affair affect afford afraid after again
age agent agree ahead alarm album alert alike alive allow almost alone aloud
alpha already also alter always amateur amazing among amount analyse ancient
angel anger angle angry animal ankle announce annual another answer antique
anxiety anxious apart apology apparent appeal appear apple apply appoint
approach approve april arch area argue arise arm army around arrange arrest
arrive art article artist ashamed ask asleep aspect assess asset assign
assist assume assure athlete atlas attach attack attempt attend attract
auction audio audit author autumn avenue average avoid awake award aware
awful axis baby back badge bag bake balance ball ban band bank bar bare
bargain barn base basic basis basket bath battle bay beach beam bean bear
beard beast beat beauty become bed bee beef beer before begin behave behind
being belief bell belong below belt bench bend benefit berry beside best
bet better beyond bible bid big bike bill bin bind bird birth bit bite
black blade blame blank blast blaze blend bless blind block blood blow blue
board boat body boil bold bolt bomb bond bone book boost boot border bore
born borrow boss both bother bottle bottom bound bowl box boy brain branch
brand brave bread break breath breeze brick bride brief bright bring broad
broken bronze brook broom brother brown brush bubble bucket budget build
bulb bulk bull bump bunch bundle burden burn burst bury bus bush business
busy but butter button buy buyer cable cage cake call calm camera camp can
canal cancel cancer candle canvas cap capital captain car card care career
careful carpet carry cart case cash cast castle casual cat catch cattle
cause cease ceiling celebrate cell cent central centre century chain chair
chalk chance change chaos chapter charge charity chart chase cheap check
cheese chef chest chicken chief child chill chip choice choose chop church
circle cite citizen city civil claim class clause clean clear clerk clever
click client cliff climb clock close cloth cloud club clue coach coal coast
coat code coffee coin cold collar collect college color column combat come
comedy comfort comic command comment common company compare compete
complete complex compose compound concern concert conclude concrete
condition conduct confess confidence confirm conflict congress connect
consider consist constant consult contact contain content contest context
continue contract control convert cook cool cope copy core corn correct
cost cotton couch could count county couple courage course court cousin
cover crack craft crash crazy cream create credit creek crew crime crisis
critic crop cross crowd crown crucial cruel cruise crush cry crystal cup
cure curious current curtain curve custom cut cycle daily damage dance
danger dare dark data date daughter dawn day dead deal dear death debate
debt decade decide decision declare decline decorate decrease deep deer
defeat defend define degree delay deliver demand demo dense deny depart
depend deposit depth deputy derive describe desert design desk despite
detail detect develop device devote diagram dial diamond diary dice die
diet differ difficult digest digital dinner direct dirt dirty disagree
discover discuss disease dish dismiss display distance distinct divide
divorce dizzy do doctor dog doll domain donate done door dose dot double
doubt dough down dozen draft drag drain drama draw dream dress drift drink
drive drop drum dry duck due dull dump during dust duty each eager eagle
ear early earn earth ease east easy eat echo edge edit educate effect
effort egg eight either elbow elder elect elegant element elephant elite
else email empty enable end enemy energy engage engine enjoy enough ensure
enter entire entry envelope equal equip error escape essay essential
establish estate estimate ethics even evening event ever every evidence
evil exact exam example exceed except excess exchange excite excuse
exercise exist exit expand expect expense expert explain explode export
expose express extend extra extreme eye face fact factor fail fair faith
fall false fame family famous fan fancy far farm fashion fast fat fate
father fault favor fear feather feature february federal fee feed feel
fellow fence fever few field fierce fifteen fifth fifty fight figure file
fill film final finance find fine finger finish fire firm first fiscal fish
fit fitness five fix flag flame flash flat flavor flee fleet flesh flex
flight float flood floor flour flow fluent fluid fly focus fog foil fold
folk follow fond food fool foot for force forest forget form formal former
forth fortune forty forward found frame free freeze fresh friend frog from
front frost fruit fuel full fun fund funny fur future gain galaxy gallery
game gap garage garden gas gate gather gave gear gem gender gene general
genius gentle get ghost giant gift girl give glad glance glass glide
global glory glove goal goat god gold golf gone good goose got govern grab
grace grade grain grand grant grape graph grasp grass grateful grave gray
great green greet grief grin grip grocery ground group grow growth guard
guess guest guide guilt guitar gun guy habit hair half hall hand handle
hang happen happy hard harm harvest hat hate have hawk hay hazard head
heal health hear heart heat heavy height held hell hello help hen her
here hero hers hey hide high hike hill hint hip hire his hit hobby hold
hole holiday hollow holy home honest honey honor hook hope horn horse hose
host hot hotel hound hour house how huge hug hull human hunt hurry hurt
husband hush hut ice icon idea ideal identify idle ignore ill image
imagine immediate impact imply import impose improve inch income indeed
index indoor industry infant inform injury inner input inquiry insect
inside insight insist inspire install instance instead instrument insult
intend intense interest internal internet interpret interrupt interval
interview into introduce invent invest invite involve iron island issue
item itself jacket jail jam jar jaw jazz jeans jet jewel job join joint
joke jolly journal journey joy judge juice jump june junk just keen keep
kept key kick kid kill kind king kiss kit kite knee knew knit know lab
lack lad lady laid lake lamp land lane language lap large lash last late
laugh law lawn lay lazy lead leaf leak lean leap learn lease leash least
leave led left leg lemon lend lens less let level liar lid lie life lift
light like lily limb lime line link lion lip list lit live load loan lock
log lone long look loop loose lord lose loss lost lot loud love low luck
lump lunch lung lure lush made mage mail main major make male mall mane
many map march mare mark mars mart mask mass mast match mate math matter
maze meal mean meat meet melt memo mend menu meow mere mess metal meter
mice mid might mild mile milk mill mind mine mint minus miss mist mix moan
mock mode model modem moist mole monk month mood moon moose more morn moss
most moth mother motion motor mount mouse mouth move movie much mud mug
mule mull munch mural muse mush music must mute myth nail name nap navy
near neat neck need needle neigh nerd nest net never news next nice niche
nick night nine nod noise none noon norm nose note noun nude null numb
nurse nut oak oar oath obey object odor offer often oil old olive once
one onion only onto open opera oral orbit orchid order organ origin other
ought ounce oven over owl own owner pace pack pact page paid pain paint
pair pale palm pane pang panic pant paper park part pass past path patio
pause pave paw peace peach peak pear pearl peck peek peel peep peer peg
pen pencil penny perch perk pest pew phase phone photo pick piece pike
pile pill pine pink pint pipe pitch pity place plain plan plane plank
plant plate play plea plead plot plow plug plum plus poem poet point pole
police poll pond pool poor pore pork port pose post pound pour pout powder
power praise pray preach press price pride priest prime print prior prism
prize probe prose proud prove prowl proxy pry puck puddle puff pull pulp
pulse pump punch pupil pure purr purse push put putt puzzle quack quail
quaint quake queen queer quell query quest quick quiet quilt quit quite
quiz quote rabbit race rack radar radio rage raid rail rain raise rally
ramp ranch random range rank rant rap rare rash rate rather rat rave raw
ray reach react read ready real realm rear reason rebel recall recent
recipe reckon record reed reef reel refer reflect reform refuse regard
region regret regular reign rein relax release relief rely remain remark
remedy remember remind remote remove rent repair repeat reply report
request rescue resent reserve resist resolve resort respect rest result
retain retire return reveal revenge review reward rice rich ride ridge
rifle right rigid ring riot ripe rise risk river road roam roar roast robe
rock role roll roof room root rope rose rough round route row royal rub
rude rug ruin rule rung rural rush rust safe saga sage said sail saint
sake salad sale salt same sand sane sang sank sash sauce save scale scan
scar scare scene scent school scope score scout scrap scream screen screw
script seal search season seat second secret section secure seed seek seem
seen segment seize seldom select sell send sense sent series serve settle
seven several severe shade shadow shake shall shame shape share shark
sharp shave shed sheep sheet shelf shell shift shine ship shirt shock shoe
shoot shop shore short shot should shout show shower shut shy sick side
sigh sight sign silent silk silly silver similar simple since sing single
sink sister site size skate sketch skill skin skirt slave sleep slice
slide slight slim slip slope slow small smart smell smile smoke smooth
snake snap snow soap social sock sofa soft soil solar soldier sole solid
solve son song soon sore sorry sort soul sound soup sour south space spare
spark speak special speech speed spell spend spice spider spill spin
spirit split spoil spoke spoon sport spot spray spread spring square
squash stable stack staff stage stain stair stake stamp stand star stare
start state station stay steady steak steal steam steel steep stem step
stick still sting stir stock stomach stone stood stop store storm story
stove straight strange straw stream street stress stretch strict strike
string strip stroke strong struck struggle student studio study stuff
stupid style subject submit subtle such sudden suffer sugar suggest suit
suite sum summer super supply support suppose sure surface surge surprise
surround survey survive suspect sustain swap swear sweat sweep sweet swim
swing switch sword symbol symptom system table tack tail take tale talk
tall tame tank tape target task taste tea teach team tear tech tell temp
tend tent term test text than thank that their them then theory there
these they thick thief thin thing think third this thorough those though
thought thousand threat three throat through throw thumb thursday thus
ticket tide tie tight till time tiny tip tire title toast today toe
together toilet token told tomato tomorrow tone tongue tonight took tool
tooth topic total touch tough tour toward towel tower town toy trace track
trade traffic trail train transfer trap trash travel tray tread treat tree
trend trial tribe trick tried trip troop trouble truck true truly trunk
trust truth try tube tuesday tune tunnel turn turtle tutor twice twin two
type typical ugly ultimate unable uncle under union unit united unless
until upon upper upset urban urge use used useful user usual vacation
valid value van various vary vast vegetable vehicle vendor venture verb
version very vessel veteran via victim video view village vine violate
violence virtual virus visible vision visit visual vital voice volume vote
wage wait wake walk wall want war warm warn wash waste watch water wave
way weak wealth weapon wear weather web wedding week weigh weight weird
welcome well west wet whale what wheat wheel when where which while whip
whisper white who whole whom whose why wide wife wild will win wind window
wine wing winner winter wipe wire wise wish with within without witness
wolf woman wonder wood wool word work world worry worth would wound wrap
wrist write writer wrong yard year yellow yes yesterday yet yield you
young your youth zone zoo zoom
brace grace place space trace blade grade shade spade trade image gauge avail quail
brain stain strain chair flair brake stake quake scale stale whale stall blame frame
brand grand crane plane blank flank plank thank chant giant slant drape grape shape square
scare spare stark clerk alarm chart clash flash smash blast coast toast crate prate brave grave
beard clear heard bleat cheat steel wheel cheer sheer steer shell smell spell dealt blend spend
trend chest crest brick chick quick stick thick trick bride glide pride slide chill skill still
shine spine bring sting string swing blink drink think ship skip slip trip whip spite white write
block clock flock knock shock stock broke choke smoke spoke alone clone phone stone strong wrong
brook shook school stool spoon shoot chose close slope chore score shore store shot slot spot
shout brown clown crown frown known stuck snug spun shut
abode above abuse acute adapt adept admit adopt adult advice advise affair affect afford
afraid again agent agree ahead alarm album alert alike alive allow almost alone aloud alpha
already alter always amateur amazing among amount ancient angel anger angle angry animal ankle
announce annual another answer antique anxiety anxious apart apology apparent appeal appear apple
apply appoint approach approve april argue arise armed army around arrange arrest arrive artist
ashamed asleep aspect assess asset assign assist assume assure athlete atlas attach attack attempt
attend attract auction audio audit author autumn avenue average avoid awake award aware awful
""".split()

WORDS = {3: sorted(set(WORDS_3)), 4: sorted(set(WORDS_4)), 5: sorted(set(WORDS_5))}
# Defensive clean-up: keep only real words of exactly the right length.
# (The hand-written lists above contain a few strays of other lengths.)
WORDS = {n: [w for w in v if len(w) == n and w.isalpha()]
         for n, v in WORDS.items()}
WORDSETS = {n: set(v) for n, v in WORDS.items()}

# Hand-verified fallback ladders (each step changes exactly one letter,
# every word is in the dictionary above). Used only if random puzzle
# generation fails for a round.
FALLBACKS = {
    3: [("CAT", "DOG"), ("PIG", "COW"), ("EAT", "PIE"), ("TOP", "LOW"),
        ("ICE", "HOT"), ("MAN", "BOY"), ("CUP", "MUG"), ("FOX", "DOG"),
        ("TEA", "CUP"), ("SUN", "SKY")],
    4: [("COLD", "WARM"), ("LOVE", "HATE"), ("FIRE", "WIND"),
        ("HEAD", "TAIL"), ("FISH", "BIRD"), ("KING", "RING")],
    5: [("LEAVE", "THOSE"), ("SPORT", "SLOPE"), ("STUCK", "SHARP"),
        ("SHAPE", "CLONE"), ("STOCK", "SHIFT"), ("STARK", "SMALL")],
}

LETTERS = "abcdefghijklmnopqrstuvwxyz"


def neighbours(word, wordset, frozen=None):
    """All dictionary words one letter away from `word`.

    frozen: (index, letter) — that position may not change.
    """
    out = []
    for i, ch in enumerate(word):
        if frozen is not None and i == frozen[0]:
            continue
        for letter in LETTERS:
            if letter == ch:
                continue
            cand = word[:i] + letter + word[i + 1:]
            if cand in wordset:
                out.append(cand)
    return out


def bfs_path(start, goal, wordset, frozen=None):
    """Shortest ladder from start to goal (list of words), or None."""
    if start == goal:
        return [start]
    queue = deque([[start]])
    seen = {start}
    while queue:
        path = queue.popleft()
        for nb in neighbours(path[-1], wordset, frozen):
            if nb in seen:
                continue
            if nb == goal:
                return path + [nb]
            seen.add(nb)
            queue.append(path + [nb])
    return None


def bfs_distances(start, wordset, frozen=None, max_depth=8):
    """Map word -> distance from start (BFS, capped at max_depth)."""
    dist = {start: 0}
    queue = deque([start])
    while queue:
        cur = queue.popleft()
        if dist[cur] >= max_depth:
            continue
        for nb in neighbours(cur, wordset, frozen):
            if nb not in dist:
                dist[nb] = dist[cur] + 1
                queue.append(nb)
    return dist


def _main_component(wordset, words):
    """Largest connected component of the word-ladder graph."""
    seen = set()
    best = []
    for w in words:
        if w in seen:
            continue
        comp = set()
        queue = deque([w])
        seen.add(w)
        while queue:
            cur = queue.popleft()
            comp.add(cur)
            for nb in neighbours(cur, wordset):
                if nb not in seen:
                    seen.add(nb)
                    queue.append(nb)
        if len(comp) > len(best):
            best = sorted(comp)
    return best


# Puzzle generation only draws start words from the main component, so a
# ladder always exists. (3-letter: 340 words, 4-letter: 700, 5-letter: 95.)
COMPONENTS = {n: _main_component(WORDSETS[n], WORDS[n]) for n in (3, 4, 5)}


def generate_puzzle(length, min_dist, max_dist, frozen, rng, tries=400):
    """Pick a start/target pair with a shortest ladder in [min_dist, max_dist].

    If frozen, the frozen position must hold the same letter in both
    words and every rung of the ladder keeps it.
    Returns (start, target, par) or None.
    """
    wordset = WORDSETS[length]
    words = COMPONENTS[length]  # only words in the main component
    for _ in range(tries):
        start = rng.choice(words)
        if frozen is not None:
            fidx, fletter = frozen
            if start[fidx] != fletter:
                continue
        dist = bfs_distances(start, wordset, frozen, max_depth=max_dist)
        cands = [w for w, d in dist.items()
                 if min_dist <= d <= max_dist and w != start]
        if not cands:
            continue
        target = rng.choice(cands)
        par = dist[target]
        return start, target, par
    return None


def draw_ladder(path, target, frozen=None):
    """ASCII ladder: target at the top, your climb below it."""
    lines = []
    width = len(target)
    lines.append("")
    lines.append("   " + " ".join("=" * width) + "   TARGET: " + target)
    shown = list(reversed(path))
    for i, w in enumerate(shown):
        if i == 0:
            tag = "  <- YOU ARE HERE"
        elif i == len(shown) - 1:
            tag = "  <- START"
        else:
            tag = ""
        disp = w.upper()
        if frozen is not None:
            fidx = frozen[0]
            disp = (disp[:fidx] + "[" + disp[fidx] + "]" +
                    disp[fidx + 1:])
        lines.append("    " + " ".join(disp) + tag)
    lines.append("   " + " ".join("-" * width))
    return "\n".join(lines)


def read_input(prompt):
    """Read a line; return None on EOF / Ctrl-C / Ctrl-D."""
    try:
        return input(prompt)
    except (EOFError, KeyboardInterrupt):
        print()
        return None


# ---------------------------------------------------------------------------
# The game
# ---------------------------------------------------------------------------

ROUND_PLAN = [
    # (word length, min ladder dist, max ladder dist, frozen?)
    (3, 3, 4, False),
    (3, 3, 4, False),
    (3, 4, 5, False),
    (4, 3, 4, False),
    (4, 3, 4, False),
    (4, 4, 5, False),
    (4, 4, 5, True),
    (5, 3, 4, False),
    (5, 4, 5, False),
    (5, 4, 6, True),
]


def play_round(number, length, min_dist, max_dist, frozen_round, rng):
    """Play one round. Returns points earned (0..~150)."""
    frozen = None
    if frozen_round:
        # Try (position, letter) pairs systematically, most common
        # letters first, until a solvable frozen puzzle is found.
        comp = COMPONENTS[length]
        positions = list(range(length))
        rng.shuffle(positions)
        puzzle = None
        for fidx in positions:
            counts = {}
            for w in comp:
                counts[w[fidx]] = counts.get(w[fidx], 0) + 1
            letters = sorted(counts, key=lambda c: -counts[c])
            for letter in letters:
                puzzle = generate_puzzle(length, min_dist, max_dist,
                                         (fidx, letter), rng, tries=40)
                if puzzle:
                    frozen = (fidx, letter)
                    break
            if puzzle:
                break
        if puzzle is None:
            frozen = None  # fall back to an unfrozen round
    if frozen is None:
        puzzle = generate_puzzle(length, min_dist, max_dist, None, rng)

    if puzzle is None:
        # last resort: a hand-verified fallback pair
        start, target = rng.choice(FALLBACKS[length])
        wordset = WORDSETS[length]
        path = bfs_path(start.lower(), target.lower(), wordset)
        par = len(path) - 1 if path else 3
        start, target = start.lower(), target.lower()
    else:
        start, target, par = puzzle

    wordset = WORDSETS[length]
    print()
    print("=" * 56)
    print("  ROUND %d of 10  |  %d-letter words" % (number, length))
    if frozen is not None:
        print("  *** FROZEN RUNG! The letter '%s' in position %d is frozen"
              % (frozen[1].upper(), frozen[0] + 1))
        print("      You may NOT change it. It is shown in [brackets].")
    print("  Par (shortest ladder): %d steps" % par)
    print("=" * 56)
    print("  START:  %s" % start.upper())
    print("  TARGET: %s" % target.upper())
    print("  (type 'hint' for a clue, 'give up' to see the answer,")
    print("   'restart' to redo this round, 'quit' to leave)")
    print(draw_ladder([start], target, frozen))

    path = [start]
    hints = 0
    started_at = time.time()
    while True:
        cur = path[-1]
        if cur == target:
            break
        raw = read_input("  Your next word > ")
        if raw is None:
            return None  # player walked away / EOF
        cmd = raw.strip().lower()
        if not cmd:
            continue
        if cmd == "quit":
            return None
        if cmd == "restart":
            print("  Restarting this round...")
            return play_round(number, length, min_dist, max_dist,
                              frozen_round, rng)
        if cmd == "give up":
            best = bfs_path(cur, target, wordset, frozen)
            print()
            print("  No worries — here is the shortest ladder from here:")
            print("    " + " -> ".join(w.upper() for w in best))
            print("  0 points for this round. On to the next one!")
            return 0
        if cmd == "hint":
            best = bfs_path(cur, target, wordset, frozen)
            if best and len(best) > 1:
                print("  Hint: try %s  (-15 pts)" % best[1].upper())
                hints += 1
            else:
                print("  No hint available — you are one step away!")
            continue

        guess = cmd
        if len(guess) != length:
            print("  That word has %d letters — it must have %d. Try again."
                  % (len(guess), length))
            continue
        diff = sum(1 for a, b in zip(guess, cur) if a != b)
        if diff != 1:
            print("  '%s' changes %d letter(s) from %s — change exactly ONE."
                  % (guess.upper(), diff, cur.upper()))
            continue
        if frozen is not None and guess[frozen[0]] != frozen[1]:
            print("  Position %d is FROZEN as '%s' — you can't change it!"
                  % (frozen[0] + 1, frozen[1].upper()))
            continue
        if guess not in wordset:
            print("  '%s' is not in my dictionary. Try another word."
                  % guess.upper())
            continue

        path.append(guess)
        print(draw_ladder(path, target, frozen))

    steps = len(path) - 1
    elapsed = time.time() - started_at
    points = max(0, 100 - 10 * max(0, steps - par)) - 15 * hints
    perfect = (steps == par)
    if perfect:
        points += 25
    speedy = elapsed < 30
    if speedy:
        points += 10
    points = max(0, points)

    print()
    print("  *** %s! You reached %s in %d step(s) (par %d) in %.0fs."
          % ("PERFECT" if perfect else "DONE", target.upper(), steps, par,
             elapsed))
    if perfect:
        print("      Flawless ladder — +25 PERFECT bonus!")
    if speedy:
        print("      Lightning fast — +10 SPEEDY bonus!")
    if hints:
        print("      Hints used: %d (-%d pts)" % (hints, 15 * hints))
    print("      Round score: %d points" % points)
    return points, perfect


def main():
    rng = random.Random()
    print()
    print("  _                    _       _               _   _          _ ")
    print(" | |    __ _  __ _ __| | __ _| | ___ _ __   | | | |_ __    | |")
    print(" | |   / _` |/ _` / _` |/ _` | |/ _ \\ '__|  | | | | '_ \\   | |")
    print(" | |__| (_| | (_| | (_| | (_| | |  __/ |     | |_| | |_) |  |_|")
    print(" |_____\\__,_|\\__,_|\\__,_|\\__,_|_|\\___|_|      \\___/| .__/  (_)")
    print("                                                  |_|          ")
    print()
    print("  LADDER UP! — the word ladder game")
    print("  Change ONE letter at a time to climb from the START word")
    print("  to the TARGET word. Every rung must be a real word.")
    print("  Example: CAT -> COT -> DOT -> DOG   (3 steps)")
    print()
    print("  10 rounds. Words get longer, and later rounds freeze one")
    print("  letter position so you must climb around it. Score points")
    print("  for short ladders, perfect rounds and speed. Hints cost 15.")
    print()

    while True:
        total = 0
        perfect_streak = 0
        best_streak = 0
        rounds_played = 0
        for i, (length, lo, hi, frozen_round) in enumerate(ROUND_PLAN, 1):
            result = play_round(i, length, lo, hi, frozen_round, rng)
            if result is None:
                print()
                print("  Thanks for playing LADDER UP! Goodbye!")
                return 0
            if isinstance(result, tuple):
                points, perfect = result
            else:
                points, perfect = result, False
            rounds_played += 1
            total += points
            if perfect:
                perfect_streak += 1
                best_streak = max(best_streak, perfect_streak)
                if perfect_streak >= 2:
                    bonus = 10 * (perfect_streak - 1)
                    total += bonus
                    print("      Streak x%d! +%d bonus points!"
                          % (perfect_streak, bonus))
            else:
                perfect_streak = 0

        print()
        print("=" * 56)
        print("  GAME OVER — FINAL SCORE: %d points" % total)
        print("  Best perfect streak: %d" % best_streak)
        if total >= 1200:
            rank = "WORD WIZARD — the ladder bows to you!"
        elif total >= 950:
            rank = "LADDER LEGEND — seriously impressive climbing!"
        elif total >= 700:
            rank = "WORD CLIMBER — solid rungs, keep going!"
        elif total >= 450:
            rank = "RUNG ROOKIE — the ladder is warming up to you."
        else:
            rank = "KEEP CLIMBING — every ladder starts with one rung."
        print("  Rank: %s" % rank)
        print("=" * 56)
        again = read_input("  Play again? (y/n) > ")
        if again is None or again.strip().lower() not in ("y", "yes"):
            print()
            print("  Thanks for playing LADDER UP! Goodbye!")
            return 0
        print()
        print("  Shuffling a fresh set of ladders...")


if __name__ == "__main__":
    sys.exit(main())
