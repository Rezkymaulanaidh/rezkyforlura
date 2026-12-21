# Referensi gaya visual — Lemo-Opuscar

Katalog **99 gaya film** dari [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) (commit `439b98af08b0`), disalin ke repo ini sebagai bahan referensi tema visual channel **RFL / RezkyForLura**.

> **Lisensi:** dokumen (semua `*.md`, termasuk `STYLE.md`, `DIRECTOR.md`, `TECHNIQUE.md`) berlisensi **CC BY-NC 4.0** (atribusi, non-komersial). Lihat `LICENSE-NOTICE.md`. Salinan ini untuk referensi internal, bukan untuk dijual/diredistribusi komersial. Demo film, aset, font, dan sampel pihak ketiga **tidak** disalin.

## Cara pakai di pipeline RFL

- Setiap gaya punya folder `styles/<slug>/` berisi `STYLE.md` (aturan visual, warna, tipografi, gerak, kamera, suara) dan `style.json` (metadata).
- Pilih 1 gaya yang paling cocok dengan topik, baca `STYLE.md`-nya, lalu adaptasi ke aturan channel: **1920×1080, 60fps, HyperFrames**, palet gelap minimalis logo RFL, bahasa Indonesia, tone santai, VO dari user, SFX/BGM sintesis numpy.
- Gaya bertanda **✦** butuh generator gambar (tidak dipakai di pipeline ini) — hindari atau ganti pendekatannya.
- Gaya-gaya ini berasal dari library yang merender 24fps dengan canvas/WebGL; di repo RFL semuanya hanya **referensi arah seni/tema** — implementasi tetap lewat `compositions/*.html` + HyperFrames.
- Jangan meniru cerita/demo filmnya; ambil bahasa visualnya saja. Panduan direkting: `DIRECTOR.md`; panduan teknis asli: `TECHNIQUE.md`.

## Rekomendasi gaya untuk topik channel (sains, tragedi/kisah nyata, psikologi, filsafat)

| Folder | Gaya | Topik yang cocok | Kenapa |
|---|---|---|---|
| [`dark-documentary`](styles/dark-documentary/STYLE.md) | Radar Sweep Documentary | Rekonstruksi peristiwa gelap, suasana investigasi, tragedi. | Paling cocok sebagai gaya utama channel. |
| [`visual-investigation`](styles/visual-investigation/STYLE.md) | Visual Investigation | Kronologi bencana/kecelakaan, bukti dan saksi. | Penyelidikan visual dengan data dan timeline. |
| [`archive-lighttable`](styles/archive-lighttable/STYLE.md) | Archive Light Table | Liputan arsip, dokumen sejarah, analisa bukti. | Meja arsip/bukti autentik. |
| [`newsreel`](styles/newsreel/STYLE.md) | 1920s Newsreel | Kisah sejarah, era lampau, peringatan peristiwa. | Nuansa arsip film lama. |
| [`halftone-dossier`](styles/halftone-dossier/STYLE.md) | Halftone Dossier | Berkas kasus, investigasi, cerita misteri. | Cetak koran/berkas rahasia. |
| [`blueprint`](styles/blueprint/STYLE.md) | Blueprint | Teknologi, rekayasa, cara kerja benda sains. | Diagram teknis biru. |
| [`microscope`](styles/microscope/STYLE.md) | Under the Microscope | Biologi, kimia, sains skala mikro. | Narasi ilmiah lewat lensa mikroskop. |
| [`dataviz`](styles/dataviz/STYLE.md) | Data Storytelling | Data sains, statistik, tren. | Grafik data bergerak. |
| [`map-explainer`](styles/map-explainer/STYLE.md) | 3D Map Explainer | Geografi, bencana alam, geopolitik. | Peta 3D menjelaskan lokasi. |
| [`pen-plotter`](styles/pen-plotter/STYLE.md) | Pen Plotter | Fakta angka, astrofisika, matematika. | Garis presisi seperti plotter. |
| [`oscilloscope-math`](styles/oscilloscope-math/STYLE.md) | Oscilloscope Math | Fisika gelombang, sinyal, matematika. | Visual osiloskop. |
| [`assembly-line-diagram`](styles/assembly-line-diagram/STYLE.md) | Assembly-Line Diagram | Cara kerja mesin/proses industri. | Diagram proses langkah demi langkah. |
| [`hardcore-info`](styles/hardcore-info/STYLE.md) | Line-Art Cutaway | Anatomi, struktur, teknologi. | Gambar potongan garis. |
| [`precise-mechanism`](styles/precise-mechanism/STYLE.md) | Color-Coded Mechanism | Jam, mesin, mekanisme rumit. | Diagram mekanisme berwarna. |
| [`ink-wash`](styles/ink-wash/STYLE.md) | Chinese Ink Wash | Filsafat, refleksi, kisah kontemplatif. | Tinta lembut untuk renungan. |
| [`chalkboard`](styles/chalkboard/STYLE.md) | Chalkboard | Filosofi, konsep abstrak, pengantar sains. | Papan tulis klasik. |
| [`one-line`](styles/one-line/STYLE.md) | One-line Drawing | Filsafat/psikologi naratif, perjalanan ide. | Satu garis kontinu. |
| [`pictogram-motion`](styles/pictogram-motion/STYLE.md) | Pictogram Motion | Sosiologi, psikologi massa, statistik manusia. | Ikon orang bergerak. |
| [`countdown`](styles/countdown/STYLE.md) | Live Countdown Split-screen | Momen dramatis per detik (kecelakaan, misi). | Split-screen real-time. |
| [`pip-simulation`](styles/pip-simulation/STYLE.md) | Blob Simulation | Perilaku kelompok, teori sosial, psikologi massa. | Simulasi kerumunan. |
| [`paper-lantern`](styles/paper-lantern/STYLE.md) | Paper-cut Lightbox | Kisah tragedi yang emosional, legenda. | Cahaya hangat berlapis. |
| [`silkscreen-poster`](styles/silkscreen-poster/STYLE.md) | Silkscreen Travel Poster | Esai visual singkat, opini. | Poster era 60-70an. |
| [`silent-film`](styles/silent-film/STYLE.md) | 1920s Silent Film | Cerita lama, satire, sejarah awal. | Film bisu glamor/komedi. |

Cari gaya lain di katalog lengkap di bawah — semuanya bisa diadaptasi.

## Katalog lengkap (99 gaya)

### Edit & Dokumenter (8 gaya)

| # | Gaya | Folder | Cocok untuk | Demo film | Ide/deskripsi (asli) |
|---|---|---|---|---|---|
| 01 | Caption News | [`caption-news`](styles/caption-news/STYLE.md) | Social news, Report explainers, Data shorts | *The Bee Ledger* | America lost 1.3 million bee colonies, yet the count rose 6 %: a news short that works with the sound off. |
| 02 | 1920s Newsreel | [`newsreel`](styles/newsreel/STYLE.md) | History stories, Fads & eras, Anniversaries | *Knock-Knee Alert* | 1926: the papers say the Charleston will ruin America's knees; at Ford's own picnic the kids dance it anyway. |
| 03 | Live Countdown Split-screen | [`countdown`](styles/countdown/STYLE.md) | Launches, Countdowns, Live events | *Counting Itself Down* | The last minute of the Artemis II launch, uncut: one cell opens to nine, and they merge into one at ignition. |
| 04 | City Symphony | [`city-symphony`](styles/city-symphony/STYLE.md) | City films, Music montages, Openers | *One Day in New York* | One day in New York in time-lapse: rivers of light, a grid on the sixteenths, 1899 beside today. |
| 05 | Visual Investigation | [`visual-investigation`](styles/visual-investigation/STYLE.md) | Reconstructions, Fact-checks, Incident reports | *The Hindenburg: Four Minutes, 32 Seconds* | Newsreel, photos, testimony and the 1937 inquiry on one clock: five sources point to the same spot. |
| 06 | Constructivist Montage | [`kino-montage`](styles/kino-montage/STYLE.md) | Industry histories, Milestones, Collective effort | *410 Days* | The Empire State's 1931 brochure credits its builders; the site film and Hine's photos answer: 2,500 a day. |
| 07 | Sports Telestrator | [`telestrator`](styles/telestrator/STYLE.md) | Sports analysis, Match recaps, Coaching | *Freeze Frame* | Down 3–0 at half-time, Fenerbahçe scored three in 12 minutes: freeze, draw, split screen, shot map. |
| 08 | Broadcast News Package | [`news-package`](styles/news-package/STYLE.md) | News round-ups, Bulletins, Market updates | *The Week in AI* | Four AI stories from one week in a full on-air package: rundown, headline strap, price board, spec card. |

### Lukisan & Ilustrasi (5 gaya)

| # | Gaya | Folder | Cocok untuk | Demo film | Ide/deskripsi (asli) |
|---|---|---|---|---|---|
| 09 | Crayon Picture Book | [`crayon-book`](styles/crayon-book/STYLE.md) | Picture books, Bedtime stories, Kids' learning | *The Moon Can't Sleep* | The moon can't sleep, so a little girl climbs onto the roof to sing it a lullaby. |
| 10 | Watercolor Brush | [`watercolor`](styles/watercolor/STYLE.md) | Nature documentary, Travel, Science explainers | *Follow the Rain* | Follow the rain from Australia's red desert heart to its green coast in one unbroken painted walk. |
| 11 | Impasto Oil Painting | [`impasto`](styles/impasto/STYLE.md) | Music videos, Art & culture, Emotional ads | *The Colour of Rain* | In a grey, rainy square one red umbrella opens, and a waltz paints the whole plaza in colour. |
| 12 | Urban Sketch · Pen & Wash | [`urban-sketch`](styles/urban-sketch/STYLE.md) | City & travel, Architecture, Lifestyle brands | *Where the Wind Went* | A park that is only a pen sketch; wherever the wind carries her straw hat, colour follows. |
| 13 | Colored-Pencil Science Illustration | [`colored-pencil`](styles/colored-pencil/STYLE.md) | Natural-science cutaways, Picture-book explainers, Hidden structures and processes | *The Other Half* | Do trees feed each other? A pencil drawing sinks below the grass, follows one grain of sugar along a fungal thread to the next tree, and pulls back over a whole wood joined underground. |

### Sketsa & Papan Tulis (7 gaya)

| # | Gaya | Folder | Cocok untuk | Demo film | Ide/deskripsi (asli) |
|---|---|---|---|---|---|
| 14 | One-line Drawing | [`one-line`](styles/one-line/STYLE.md) | Brand stories, Life milestones, Minimal ads | *The Line That Never Lifted* | One unbroken line draws a whole life, then the pen passes to a child. |
| 15 | Whiteboard Explainer | [`whiteboard`](styles/whiteboard/STYLE.md) | Explainers, Online courses, Science | *Einstein in Your Pocket* | How your phone knows where you are: GPS, atomic clocks, and the 38 microseconds relativity adds every day. |
| 16 | Chalkboard | [`chalkboard`](styles/chalkboard/STYLE.md) | Word origins, Myth-busting, Lessons | *The Story of Chinese Characters* | Chalk writes a popular claim about two characters, wipes it, and traces 射 back three thousand years. |
| 17 | Sketchnote | [`sketchnote`](styles/sketchnote/STYLE.md) | Lecture notes, Science explainers, One-page summaries | *How Bees Make Honey* | One bee makes 1/12 of a teaspoon of honey in her life; the pen follows one yellow drop from flower to jar until the whole page is a poster. |
| 18 | Stick-figure Explainer | [`stick-explainer`](styles/stick-explainer/STYLE.md) | Science explainers, Networks & social ideas, Data comparisons | *Six Hands Away* | A chain of hands from you to a stranger: tested with letters in 1967, explained by rings that outgrow the Earth, closed around the globe. |
| 19 | Tablet Sketch Explainer | [`ipad-sketch`](styles/ipad-sketch/STYLE.md) | Food & drink explainers, Craft and how-to, Lifestyle science | *From Cherry to Cup* | The coffee in your cup turns into a red cherry, then walks back to the cup: ripening, drying, roasting and grinding, one colour change at a time on a single pencil page. |
| 20 | Marker on Paper | [`marker-paper`](styles/marker-paper/STYLE.md) | Worked problems, Science explainers, Lessons | *How Far Can You See?* | A felt-tip marker works out how far the horizon is from a beach, then shows that climbing a hundred times higher only lets you see ten times farther. |

### Kriya Tradisional (7 gaya)

| # | Gaya | Folder | Cocok untuk | Demo film | Ide/deskripsi (asli) |
|---|---|---|---|---|---|
| 21 | Chinese Ink Wash | [`ink-wash`](styles/ink-wash/STYLE.md) | Wuxia, Cultural brands, Poetry | *The Swordsman and the River* | A swordsman crosses the river on the water and splits the current with a single stroke. |
| 22 | Shadow Puppetry | [`shadow-puppet`](styles/shadow-puppet/STYLE.md) | Myths & folklore, Heritage, Festivals | *Hou Yi Shoots the Suns* | Ten suns scorch the earth until the archer Hou Yi draws his bow, told with leather puppets on a lit screen. |
| 23 | Ukiyo-e | [`ukiyoe`](styles/ukiyoe/STYLE.md) | Travel, Japanese culture, Poetry | *Toward the Mountain* | A traveller walks toward a distant mountain; every shot is a woodblock print, a great wave at the climax, the mountain and the whole scroll at the end. |
| 24 | Red Paper-cut | [`papercut-red`](styles/papercut-red/STYLE.md) | Lunar New Year, Festive greetings, Folk tales | *Nian Comes to Town* | On New Year's Eve the beast Nian comes to town, and one girl's giant paper-cut lights up the village to scare it off. |
| 25 | Paper-cut Lightbox | [`paper-lantern`](styles/paper-lantern/STYLE.md) | Journeys and travel, Farewells and anniversaries, Places and their stories | *The Last Night Train* | An old night train makes its last run, from a snowy mountain halt through a long tunnel to the sea, its lit windows going out one by one at the end of the line. |
| 26 | Stained Glass | [`stained-glass`](styles/stained-glass/STYLE.md) | Legends, Heritage, Holiday stories | *The Dragon of the East Window* | Sunlight crosses a cathedral window from dawn to dusk, waking each pane of a knight-and-dragon tale. |
| 27 | Gilded Illumination | [`gilded-illumination`](styles/gilded-illumination/STYLE.md) | Fables and picture-book stories, Holiday and festival shorts, Brand and origin stories | *Borrowed Light* | In a painted world where only gold shines, the sun goes out; a girl carries the last lamp up the mountain and gives it its light back. |

### Cetak & Grafis Cetak (8 gaya)

| # | Gaya | Folder | Cocok untuk | Demo film | Ide/deskripsi (asli) |
|---|---|---|---|---|---|
| 28 | Risograph Print | [`risograph`](styles/risograph/STYLE.md) | Indie brands, Zines, Lifestyle | *Sunday Ride* | A Sunday-morning bike ride through the city — bakery, park, riverside — each stop adding an ink until three misregistered plates overprint. |
| 29 | Halftone Dossier | [`halftone-dossier`](styles/halftone-dossier/STYLE.md) | Humour, Pet content, Social shorts | *Case File: Chubby* | A chubby orange cat stands trial for testing gravity and 4 a.m. parkour, and walks free. |
| 30 | Woodcut Print | [`woodcut`](styles/woodcut/STYLE.md) | Folk tales, Craft brands, Book trailers | *The Bell Founder* | A village spends a whole winter casting one bell; the first time it rings, the snow stops. |
| 31 | Copperplate Engraving | [`engraving`](styles/engraving/STYLE.md) | Museum labels, Science explainers, Brand heritage | *The Honeybee, Plate VII* | A natural-history plate engraves itself: the burin cuts the copper, the bee builds up line by line, and a watercolour wash brings it to life. |
| 32 | Silkscreen Travel Poster | [`silkscreen-poster`](styles/silkscreen-poster/STYLE.md) | Destination guides, Tourism, Event posters | *The Long Way Home* | A traveller crosses the world one full-bleed screen print at a time, a ticket stub counting the distance from home, until the far side turns into the way back. |
| 33 | Scratchboard Long Take | [`printed-long-take`](styles/printed-long-take/STYLE.md) | Journeys, Wildlife, Landscapes | *Thirty-Three Cranes* | Red-crowned cranes in a Hokkaido valley, one scratchboard take, counted back from 33 to 1,927. |
| 34 | Pop Art | [`pop-art`](styles/pop-art/STYLE.md) | Everyday-object explainers, Brand and product posters, Small data stories | *The Same Banana* | Almost every banana in the shops is one plant, copied: a wall of identical prints, an old banana eaten black by dots, and a wave of colour that turns into many bananas. |
| 35 | Vintage Engraving Collage | [`vintage-collage`](styles/vintage-collage/STYLE.md) | The history of an object, Magazine-style explainers on ideas and society, Archive and collecting stories | *The Inverted Jenny* | A 1918 airmail sheet printed with its plane upside down: bought for $24, cut up and scattered, and number 66 is still missing. |

### Grafis & Tipografi (8 gaya)

| # | Gaya | Folder | Cocok untuk | Demo film | Ide/deskripsi (asli) |
|---|---|---|---|---|---|
| 36 | Swiss Motion Graphics | [`swiss-motion`](styles/swiss-motion/STYLE.md) | Brand identity, Events, Design education | *Five Rules for a Poster* | A concert poster lays itself out by five Swiss design rules; the fifth is to break just one. |
| 37 | 60s Spy Title Sequence | [`spy-titles`](styles/spy-titles/STYLE.md) | Title sequences, Event openers, Trailers | *The Velvet Cipher* | Opening titles for an imaginary 1964 spy film: a chase for a stolen key until the shapes lock into the title. |
| 38 | Art Deco | [`art-deco`](styles/art-deco/STYLE.md) | Luxury & hospitality, Galas, Invitations | *Midnight at the Starlight Hotel* | A grand hotel, 1930: a bellboy races lifts and revolving doors to deliver one letter before midnight. |
| 39 | Pictogram Motion | [`pictogram-motion`](styles/pictogram-motion/STYLE.md) | Public services and city stories, Brand and event identity films, Explainers told through signs and objects | *Left Behind* | A yellow umbrella left on a bus waits out a sunny day on the lost-property shelf, then opens with 312 others when the storm comes back: objects, vehicles, weather and signs as beat-locked geometric pictograms. |
| 40 | Bauhaus Shapes | [`bauhaus-shapes`](styles/bauhaus-shapes/STYLE.md) | Finance and economics explainers, Mechanisms and principles, Titles and chapter cards | *COMPOUND* | One dot doubles every ten years: 128 after seventy, 6.02 without compounding, and the last ten years are worth all the rest. |
| 41 | Scale Zoom Explainer | [`flat-space-explainer`](styles/flat-space-explainer/STYLE.md) | Science explainers, Scale and size, Classroom | *The Long Way Down* | A little probe whose eye is a zoom lens fires a dotted sight line at each next stop and takes us from the Milky Way down to a virus. |
| 42 | Text Flash Cuts ✦ | [`text-flash-cuts`](styles/text-flash-cuts/STYLE.md) | Suspense & drama trailers, Title sequences, Manifesto films | *Behind You* | A letter, a phone call, a wall of windows, thirteen steps: the girl who told him not to look back is always one step closer, until she turns her head. |
| 43 | Silhouette Rhythm | [`silhouette-rhythm`](styles/silhouette-rhythm/STYLE.md) | Music videos, Sports and team films, Nature and festival openers | *Half a Beat* | A flock of flamingos moves on every beat, and one young bird is always half a beat late; the ripples the others left on the water teach it the beat. |

### Diagram Garis (8 gaya)

| # | Gaya | Folder | Cocok untuk | Demo film | Ide/deskripsi (asli) |
|---|---|---|---|---|---|
| 44 | Blueprint | [`blueprint`](styles/blueprint/STYLE.md) | Engineering, Hardware launches, Tech explainers | *Patent Pending: The Cloud Catcher* | An inventor's blueprint draws, explodes and assembles a cloud-catching machine, and its revision cloud starts to rain. |
| 45 | Isometric Infographic | [`iso-infographic`](styles/iso-infographic/STYLE.md) | Process explainers, Supply chains, Annual reports | *From Bean to Cup* | A coffee's journey from the plantation to your hands, across one isometric world. |
| 46 | Exploded Teardown | [`teardown`](styles/teardown/STYLE.md) | Hardware launches, Product pages, Spec explainers | *21 Keys, Opened* | Half an open-source keyboard comes apart in one orbit, down to the chip, then closes with its real dimensions. |
| 47 | Line-Art Cutaway | [`hardcore-info`](styles/hardcore-info/STYLE.md) | Hardware explainers, Product engineering, Science education | *Where Is Your Phone's Antenna?* | A phone loses signal when held by the corner; taken apart, its metal frame turns out to be the antenna, cut into pieces your hand can bridge. |
| 48 | Color-Coded Mechanism | [`precise-mechanism`](styles/precise-mechanism/STYLE.md) | How machines work, Product and engineering explainers, Science teaching | *Three Systems Keep the Time* | A watch with no battery is cut open: its three systems are dyed one by one, the train races when the escapement is pulled out, and one slowed tick lets it all out again. |
| 49 | Instruction Manual Art | [`instruction-manual`](styles/instruction-manual/STYLE.md) | Assembly and set-up guides, Safety instructions, Product onboarding | *Step Ten* | Two first-timers build a crib from a flat-pack manual, ten steps on one 45° page; step ten was never in the manual. |
| 50 | Pen Plotter | [`pen-plotter`](styles/pen-plotter/STYLE.md) | Maps and terrain, Measurements and records, Generative and data drawings | *8848.86* | At night under a desk lamp, a pen plotter draws Mount Qomolangma from real elevation data with four pens, and writes its height last. |
| 51 | Assembly-Line Diagram | [`assembly-line-diagram`](styles/assembly-line-diagram/STYLE.md) | How a process works, Biology and medicine, Supply chains and pipelines | *The Disassembly Line* | A body cut open as a factory that runs backwards: a 12:30 sandwich is taken apart station by station, and six hours later it runs for the bus. |

### Kartun (6 gaya)

| # | Gaya | Folder | Cocok untuk | Demo film | Ide/deskripsi (asli) |
|---|---|---|---|---|---|
| 52 | 1930s Rubber Hose Cartoon | [`rubber-hose`](styles/rubber-hose/STYLE.md) | Food & drink, Retro ads, Kids | *Coffee Cup Chase* | A coffee cup chases a runaway sugar cube around the kitchen, 1930s-cartoon style. |
| 53 | 80s Cel Anime | [`cel-anime-80s`](styles/cel-anime-80s/STYLE.md) | Music videos, Game trailers, Nostalgia | *City Lights, 1987* | A courier girl rides through a rain-soaked neon city to deliver a tape before the dawn launch. |
| 54 | Sci-Fi Sitcom Toon | [`scifi-toon`](styles/scifi-toon/STYLE.md) | Comedy, Tech brands, Social shorts | *Coffee Run* | A jaded genius opens a portal just to buy coffee and tumbles through ever-stranger universes. |
| 55 | Mid-century Cartoon | [`midcentury-toon`](styles/midcentury-toon/STYLE.md) | Set-up guides, Help centres, How-to | *Meet Pip* | A robot vacuum set up in three steps, told like a 1950s classroom film. |
| 56 | Comic History Cartoon ✦ | [`comic-history`](styles/comic-history/STYLE.md) | Territorial changes in history, Light explainers on geopolitics, Market share and turf-war stories | *One Piece of Paper* | Alsace-Lorraine changed hands four times between 1871 and 1945: each time someone tore off the paper and pasted a new piece, and the woman living on it never moved. |
| 57 | Manga Panels ✦ | [`manga-panels`](styles/manga-panels/STYLE.md) | Music videos, Product launches, Anime openings | *KOMA ONE: Thirty Frames a Second* | A street photographer chases a running light to the moment the pigeons rise; her pocket camera splits that second into thirty panels. |

### Game (4 gaya)

| # | Gaya | Folder | Cocok untuk | Demo film | Ide/deskripsi (asli) |
|---|---|---|---|---|---|
| 58 | 16-bit Pixel RPG | [`pixel-rpg`](styles/pixel-rpg/STYLE.md) | Game trailers, Recaps, Nostalgia | *The Last Save Point* | At the final boss door a hero saves the game, and the save screen replays the whole journey. |
| 59 | 2.5D Pixel Art | [`hd-2d`](styles/hd-2d/STYLE.md) | Game trailers, Fantasy, Story films | *The Lampbearer* | The lighthouse goes dark; a girl carries the last flame through a night forest and up the storm cliffs. |
| 60 | Microgame Frenzy | [`microgame`](styles/microgame/STYLE.md) | Game trailers, Onboarding, Social shorts | *Five-Second Astronaut* | A clumsy cadet survives a five-second boot camp, faster and faster, until the boss: landing home. |
| 61 | Rhythm Game Show | [`game-show`](styles/game-show/STYLE.md) | Tech timelines, Year in review, Variety shows | *Rhythm of AI, 1997 → 2026* | The history of AI as a rhythm game: models take the stage on the beat, and a report card closes the show. |

### Film & Pita (5 gaya)

| # | Gaya | Folder | Cocok untuk | Demo film | Ide/deskripsi (asli) |
|---|---|---|---|---|---|
| 62 | CRT ASCII Terminal | [`ascii-crt`](styles/ascii-crt/STYLE.md) | Developer tools, Sci-fi, Tech brands | *Tranquility.log* | A moon-base AI wakes after forty years to a signal from Earth, and replies by drawing “home” in characters. |
| 63 | 1920s Silent Film | [`silent-film`](styles/silent-film/STYLE.md) | Comedy, Retro brands, Silent storytelling | *The Runaway Loaf* | A baker's boy chases a runaway loaf downhill, then breaks it in half for a hungry girl. |
| 64 | Liminal Found Footage | [`backrooms`](styles/backrooms/STYLE.md) | Horror, Mystery & ARG, Game teasers | *Night Shift Orientation* | A new night-shift hire films their first night in an endless yellow office, following the rules on the wall. |
| 65 | Scratch Film | [`scratch-film`](styles/scratch-film/STYLE.md) | Things that happen in the dark, One mark to a whole system, Small adventures told in light and shadow | *The Night Climb* | A finger-long lanternfish climbs half a kilometre in the dark, hides its shadow with its own lights, and turns out to be one of countless animals rising every night. |
| 66 | Double Exposure | [`double-exposure`](styles/double-exposure/STYLE.md) | Brand and city films, Documentary and series openings, Music video intros | *Mountains and Seas* | From the mountains to the sea as night falls: a stag, a wolf, an eagle, a salmon and a whale, each carrying its own place inside its silhouette, until the whale's harbour lands on the real shore. |

### Layar & Antarmuka (6 gaya)

| # | Gaya | Folder | Cocok untuk | Demo film | Ide/deskripsi (asli) |
|---|---|---|---|---|---|
| 67 | Dark Tech Keynote | [`dark-keynote`](styles/dark-keynote/STYLE.md) | Product launches, SaaS, Keynotes | *Room to Think* | Launch film for Tidy, a fictional app: one buried cursor snaps hundreds of windows back into place. |
| 68 | Mascot Screencast | [`living-screencast`](styles/living-screencast/STYLE.md) | Product tutorials, Feature launches, Onboarding | *Clawd Moves In* | Clawd hops out of the terminal into the Claude app and acts out plan mode and self-checks in one take. |
| 69 | Sci-fi Hologram HUD | [`hologram-hud`](styles/hologram-hud/STYLE.md) | Spec walkthroughs, Launch videos, Trade shows | *Volt · Spec Scan* | An e-bike is scanned into a hologram; target boxes lock onto the battery, motor and brakes. |
| 70 | Tabletop App Flythrough | [`desktop-flythrough`](styles/desktop-flythrough/STYLE.md) | App explainers, Workflows, Products | *Before the Ding* | A cat photo hops across app cards on a sunlit desk, from one phone to a friend's. |
| 71 | Spreadsheet Film | [`spreadsheet`](styles/spreadsheet/STYLE.md) | Data literacy, Finance & costs, Analytics explainers | *The Hidden Column* | The total says treatment B; unhide the stone-size columns and A wins every group. Simpson's paradox told in one sheet, 1 cell = 1 patient. |
| 72 | 1-bit Dither | [`one-bit-dither`](styles/one-bit-dither/STYLE.md) | History told through a chain of media, Printing, scanning and signals, Night scenes and space | *The Moon's Fax* | February 1966: the first close-up of the Moon arrives at an English radio telescope as a newspaper fax, printed one line at a time in two inks, a day early and stretched too tall. |

### Cahaya & Garis (5 gaya)

| # | Gaya | Folder | Cocok untuk | Demo film | Ide/deskripsi (asli) |
|---|---|---|---|---|---|
| 73 | Circuit Board | [`circuit-board`](styles/circuit-board/STYLE.md) | Energy, Supply chains, Devices | *Seven Milliseconds* | Rivers become copper traces as current runs 2,080 km from a dam to a phone charger. |
| 74 | Firefly Pointillism | [`firefly-pointillism`](styles/firefly-pointillism/STYLE.md) | Picture-book stories, Many becoming one, Night and nature lyric | *Shine Back* | A firefly's blink is a question: a girl gets her answer as a deer, loses every light in a storm, and asks the whole dark with the last one. |
| 75 | Flow-field Wind Lines | [`flow-field`](styles/flow-field/STYLE.md) | Storms, monsoons and other weather, Ocean currents and river floods, Any flow measured against a threshold | *Typhoon Yagi over Qiongzhou* | Thousands of ink wind lines, computed from the best track, draw Super Typhoon Yagi: the eye opening over the South China Sea, the landfall on Hainan, the spiral coming apart in Vietnam, and a whole week folded into one last line. |
| 76 | Oscilloscope Math | [`oscilloscope-math`](styles/oscilloscope-math/STYLE.md) | Maths and physics lessons, Signals and electronics, Science explainers | *The Gibbs Phenomenon* | How do you roll a square out of circles? Spinning circles stack into a square wave, until a dive into one corner finds the 9% spike that never goes away. |
| 77 | Neon Tubes | [`neon-tubes`](styles/neon-tubes/STYLE.md) | Shop openings and mascot stories, Nightlife and city-pop music videos, City and festival night idents | *Midnight Snack* | A neon cat goes out for the goldfish on the sign at the end of the street, cracks its bowl, and runs the fading fish home through the rain to the goblet on its own sign. |

### 3D & Miniatur (8 gaya)

| # | Gaya | Folder | Cocok untuk | Demo film | Ide/deskripsi (asli) |
|---|---|---|---|---|---|
| 78 | Brick Toy | [`brick-toy`](styles/brick-toy/STYLE.md) | Toys & kids, Product builds, Space | *Rocket from Spare Parts* | A brick astronaut builds a rocket from spare parts and flies to a brick moon. |
| 79 | Paper Pop-up Book | [`paper-popup`](styles/paper-popup/STYLE.md) | Children's books, Game trailers, Story films | *Pip's Paper Adventure* | A pop-up book opens on a desk; a sprite named Pip adventures through paper worlds and jumps out into ours. |
| 80 | Tilt-Shift Miniature | [`tilt-shift`](styles/tilt-shift/STYLE.md) | City promos, Real estate, Transport | *Toy Town Rush Hour* | Morning rush hour in a town that looks like a model: traffic, trains and tiny people. |
| 81 | Low-poly Isometric Island | [`lowpoly-island`](styles/lowpoly-island/STYLE.md) | Game trailers, World building, Calm content | *The Island That Grew* | An island and its village grow tile by tile from an empty sea, each tile a note, into a starry night. |
| 82 | Glass Product Render | [`glass-product`](styles/glass-product/STYLE.md) | Product launches, Consumer tech, Beauty | *Aura — Hear the Light* | Unboxing and close-ups of Aura, fictional glass earbuds, in strip-light sweeps and caustics. |
| 83 | Memphis Diorama | [`memphis-diorama`](styles/memphis-diorama/STYLE.md) | Web heroes, Ambient loops, Seasons | *Four Seasons in Pomelo Town* | One river bend, four seasons, one take; each turns when the big tree squats and springs back. |
| 84 | Isometric People Scene | [`isometric-picture-book`](styles/isometric-picture-book/STYLE.md) | Everyday rules, Queues, Comparisons | *Seventy-Two Seats* | Travellers board an isometric plane, and the order shows why one way is nearly twice as fast. |
| 85 | Crayon World 3D | [`crayon-world`](styles/crayon-world/STYLE.md) | Short stories, Tributes, Journeys | *The Butterfly* | A first-person flight over a crayon village to one flower in an old man's garden; then his eyes, and what he says. |

### Instrumen & Bukti (8 gaya)

| # | Gaya | Folder | Cocok untuk | Demo film | Ide/deskripsi (asli) |
|---|---|---|---|---|---|
| 86 | Satellite Briefing | [`satellite-briefing`](styles/satellite-briefing/STYLE.md) | Climate, News explainers, Geography | *The Map Still Says Sea* | A satellite follows the map to the Aral Sea and finds a desert; only the part someone dammed came back. |
| 87 | Engineering Briefing Board | [`briefing-board`](styles/briefing-board/STYLE.md) | Engineering, Option comparisons, Briefings | *The Ship Decides* | Four bridge types are tested on one briefing wall, and the ship that must pass under picks the winner. |
| 88 | LiDAR Survey | [`lidar-survey`](styles/lidar-survey/STYLE.md) | Heritage, Environment, Site surveys | *The Fields Under the Forest* | A laser survey strips the canopy off a Connecticut forest and finds 3.4 km of old farm walls. |
| 89 | Under the Microscope | [`microscope`](styles/microscope/STYLE.md) | Biomedicine, Materials science, Skincare science | *Measured Blue* | One continuous move from a liver slide to a single nucleus; two circles, counted pixel by pixel, differ 2.4 times in blue. |
| 90 | Archive Light Table | [`archive-lighttable`](styles/archive-lighttable/STYLE.md) | Brand history, Archive stories, Museums | *Two Seconds Short* | The telegram said 57 seconds; under a loupe, the Wrights' glass negatives and the archive say 59. |
| 91 | Security X-ray | [`security-xray`](styles/security-xray/STYLE.md) | Airport and customs screening, Parcel and cargo inspection, Product internals | *Night Shift at Lane 3* | One night at an airport screening console: a power bank, a bottle of water, and six live crabs that move in the CT. |
| 92 | Radar Sweep Documentary | [`dark-documentary`](styles/dark-documentary/STYLE.md) | History of science and engineering, Archaeology, sites and reconstructions, Astronomy, deep space and survey | *Catching the Moon* | A storm at Parkes, 21 July 1969: a 64-metre dish tipped to its limit holds on and catches the moonwalk for the world. |
| 93 | Thermal Camera | [`thermal-camera`](styles/thermal-camera/STYLE.md) | Building and energy inspection, Wildlife at night, Machines and electrics | *A Building on a Winter Night* | A thermal camera circles an old apartment block on a snowy night: a leaking window, pipes inside the walls, a cat asleep on a warm bonnet, and the same block a year after its retrofit. |

### Data & Peta (6 gaya)

| # | Gaya | Folder | Cocok untuk | Demo film | Ide/deskripsi (asli) |
|---|---|---|---|---|---|
| 94 | Data Storytelling | [`dataviz`](styles/dataviz/STYLE.md) | Data journalism, Reports, Climate & science | *A Hundred Summers* | A hundred years of summer temperatures, where the chart itself tells the story. |
| 95 | Projection-Mapped Model | [`white-model`](styles/white-model/STYLE.md) | Urban planning, Exhibitions, City data | *How a Flattened City Grew Back* | A projector paints Rotterdam's white model layer by layer, from the 1940 gap to today's towers. |
| 96 | Data Physicalization | [`data-physical`](styles/data-physical/STYLE.md) | Annual reports, Investor decks, Energy data | *Two Spirals* | Twelve years of wind and solar stacked as real plates, spiralling round a walnut dial until solar overtakes. |
| 97 | Transit Map | [`transit-map`](styles/transit-map/STYLE.md) | Transport, Growth over time, Networks | *6 Kilometres* | A printed metro map grows from one 6 km line in 1993 to 21 lines and 906 km. |
| 98 | 3D Map Explainer | [`map-explainer`](styles/map-explainer/STYLE.md) | News and geopolitics, Energy, trade and shipping, Rivers, borders and terrain | *Strait of Hormuz* | From the globe down into the strait a fifth of the world's oil squeezes through: two lanes, a cut through the sea floor, and pipelines that can carry only a fraction of it around. |
| 99 | Blob Simulation | [`pip-simulation`](styles/pip-simulation/STYLE.md) | Evolution and natural selection, Game theory and agent-based models, Epidemics, queues and markets | *Is Faster Better?* | 160 flocked Pips race for beans: the fast ones eat first and run dry first, and after 20 generations the board turns blue. |

---
Sumber: https://github.com/lemomo-ai/lemo-opuscar · commit `439b98af08b04400f8fd8a8dd19cd773c0c96532` · Lisensi dokumen CC BY-NC 4.0.
