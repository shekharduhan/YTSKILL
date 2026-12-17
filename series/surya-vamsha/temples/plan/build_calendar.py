import json

OUT = "/home/user/YTSKILL/series/surya-vamsha/temples/plan/calendar.json"

# ---------------- SERIES (18 x 5) ----------------
# slot -> list of 6 series (days 1-5, 6-10, ... 26-30)
SERIES = {
1: [
 ("कैलाश मंदिर, एलोरा: एक पहाड़ से बना मंदिर", [
  ("Kailasa Temple (Ellora Cave 16), Maharashtra", "Part 1 hook 'यह मंदिर बनाया नहीं गया… काटा गया है': Kailasa was carved out of a single basalt rock face, cut from the top downward rather than assembled from blocks."),
  ("Kailasa Temple (Ellora Cave 16), Maharashtra", "Part 2: who made it - generally credited to Rashtrakuta king Krishna I (c. 756-773 CE), some scholars say work began under Dantidurga; there is no dedicatory inscription, so the credit rests on later copper-plate records. Hook: 'जिसने इसे बनवाया… उसका नाम मंदिर पर कहीं नहीं'."),
  ("Kailasa Temple (Ellora Cave 16), Maharashtra", "Part 3: the Ravananugraha panel - Ravana trying to lift Mount Kailash while Shiva presses it down with a toe; told as the Puranic katha, shown as the famous sculpture."),
  ("Kailasa Temple (Ellora Cave 16), Maharashtra", "Part 4: the life-size stone elephants around the base, the two free-standing pillars (dhvajastambha) and the stone bridges - all left standing from the same rock. Hook: 'ये हाथी… कभी अलग से लाए ही नहीं गए'."),
  ("Kailasa Temple (Ellora Cave 16), Maharashtra", "Part 5 finale: why the name Kailasa - scholars note traces of white plaster that once made it look like snowy Mount Kailash; close the series and tease the next series in this slot (12 ज्योतिर्लिंग)."),
 ]),
 ("12 ज्योतिर्लिंग (1/3)", [
  ("Somnath, Gujarat", "Part 1: the katha behind the name Somnath - Chandra (Soma) cursed by Daksha to wane, freed by worshipping Shiva here; told as Puranic legend. Hook: 'चाँद क्यों घटता-बढ़ता है? एक कथा… एक मंदिर'."),
  ("Mallikarjuna, Srisailam, Andhra Pradesh", "Part 2: Srisailam is counted both as a Jyotirlinga (Mallikarjuna) and as a Shakti Peetha (Bhramaramba) - one hill, two sacred lists."),
  ("Mahakaleshwar, Ujjain, Madhya Pradesh", "Part 3: Ujjain was the reference meridian for time in classical Indian astronomy (Surya Siddhanta tradition) - and the Jyotirlinga here is called Mahakal, 'lord of time'. Hook: 'भारत का पुराना ग्रीनविच कौन सा शहर था?'"),
  ("Omkareshwar, Madhya Pradesh", "Part 4: Omkareshwar stands on Mandhata island in the Narmada; devotees see the island's outline as the shape of ॐ (belief, viewed from above)."),
  ("Kedarnath, Uttarakhand", "Part 5: tradition holds that Adi Shankaracharya attained samadhi behind Kedarnath; the samadhi shrine there was rebuilt and a statue unveiled in 2021. Cliffhanger into part 2 of the Jyotirlinga series."),
 ]),
 ("12 ज्योतिर्लिंग (2/3)", [
  ("Bhimashankar, Maharashtra", "Part 1: Bhimashankar sits in Sahyadri forest at the source of the Bhima river; the area is also a wildlife sanctuary known for the Indian giant squirrel."),
  ("Kashi Vishwanath, Varanasi, Uttar Pradesh", "Part 2: the present Kashi Vishwanath temple was built in 1780 by Maharani Ahilyabai Holkar; belief that Kashi gives moksha (no destruction framing)."),
  ("Trimbakeshwar, Nashik, Maharashtra", "Part 3: at Trimbakeshwar the linga is in a hollow with three small lingas, worshipped as Brahma, Vishnu and Mahesh. Hook: 'एक ज्योतिर्लिंग… जिसमें तीन देव'."),
  ("Baidyanath, Deoghar, Jharkhand", "Part 4: in Shravan, kanwariyas carry Ganga water from Sultanganj about 105 km on foot to Baidyanath (Shravani Mela)."),
  ("Nageshwar, near Dwarka, Gujarat", "Part 5: Nageshwar and the Darukavana katha - Shiva protecting devotee Supriya from the demon Daruka; told as legend. Tease part 3 of series."),
 ]),
 ("12 ज्योतिर्लिंग (3/3)", [
  ("Ramanathaswamy, Rameswaram, Tamil Nadu", "Part 1: Rameswaram's temple corridors are among the longest in any Hindu temple, and pilgrims bathe at 22 theerthams (wells) inside the complex before darshan."),
  ("Grishneshwar, near Ellora, Maharashtra", "Part 2: Grishneshwar, counted as the 12th Jyotirlinga, stands a short distance from Ellora; present temple rebuilt by Ahilyabai Holkar in the 18th century; katha of devotee Ghushma."),
  ("Jyotirlinga concept (Shiva Purana)", "Part 3: why 'jyoti'-linga - the Shiva Purana katha of Brahma and Vishnu searching for the end of an endless pillar of light; told as legend."),
  ("Dwadasha Jyotirlinga Stotram", "Part 4: the 12-line stotra 'सौराष्ट्रे सोमनाथं च…' that names all twelve in one breath; tradition attributes it to Adi Shankaracharya; belief that reciting it morning and evening removes sins."),
  ("Parli Vaijnath / Aundha Nagnath / Jageshwar", "Part 5 finale: one name, many places - devotees in different regions honour Parli Vaijnath, Aundha Nagnath, Jageshwar etc. as Jyotirlingas too; respectful, no dispute framing, every tradition honoured."),
 ]),
 ("जगन्नाथ पुरी के 5 रहस्य", [
  ("Jagannath Temple, Puri, Odisha", "Part 1: Nabakalebara - the wooden deities are replaced by new ones in certain years with an extra Ashadha month; last held in 2015. Hook: 'यहाँ भगवान… शरीर बदलते हैं'."),
  ("Jagannath Temple, Puri, Odisha", "Part 2: three brand-new wooden chariots are built every single year for the Rath Yatra and dismantled afterwards."),
  ("Jagannath Temple, Puri, Odisha", "Part 3: Anasara - after the Snana Purnima bath the deities are believed to 'fall ill' and stay out of public view for about 15 days, treated with herbal medicine."),
  ("Jagannath Temple, Puri, Odisha", "Part 4: Mahaprasad is cooked in earthen pots on wood fire in the temple kitchen and sold at Ananda Bazaar inside the temple, where people of all castes eat together."),
  ("Jagannath Temple, Puri, Odisha", "Part 5 finale: who built it - the present temple dates to the 12th century, begun by Eastern Ganga king Anantavarman Chodaganga; on top sits the Nilachakra made of eight metals (ashtadhatu)."),
 ]),
 ("अंगकोर वाट: भारत से दूर विष्णु का मंदिर", [
  ("Angkor Wat, Cambodia", "Part 1: Angkor Wat, built in the 12th century by Khmer king Suryavarman II and dedicated to Vishnu, is recognised by Guinness as the largest religious monument in the world."),
  ("Angkor Wat, Cambodia", "Part 2: unlike most Khmer temples, Angkor Wat faces west; scholars give different explanations (Vishnu's direction, or a funerary purpose) - present both as theories."),
  ("Angkor Wat, Cambodia", "Part 3: the long bas-relief gallery of Samudra Manthan - devas and asuras churning the ocean with the serpent Vasuki."),
  ("Angkor Wat, Cambodia", "Part 4: a temple that never stopped being prayed in - built for Vishnu, later used as a Buddhist temple, worship continues today; respectful, no conflict framing."),
  ("Angkor Wat, Cambodia", "Part 5 finale: the wide moat and the scale of the complex as a model of Mount Meru, the cosmic mountain; month-end follow line promising next month's series."),
 ]),
],
4: [
 ("छोटा चार धाम: हिमालय की यात्रा", [
  ("Char Dham, Uttarakhand", "Part 1: what 'Chhota Char Dham' means (Yamunotri, Gangotri, Kedarnath, Badrinath) versus the four dhams of the country, and why the traditional yatra order goes west to east starting at Yamunotri."),
  ("Yamunotri, Uttarakhand", "Part 2: at Yamunotri, pilgrims cook rice and potatoes tied in cloth in the hot spring Surya Kund and take it home as prasad."),
  ("Gangotri, Uttarakhand", "Part 3: the Bhagirath Shila at Gangotri, where King Bhagirath is believed to have done tapasya; the river's actual glacier source, Gaumukh, lies about 18-19 km further up."),
  ("Kedarnath, Uttarakhand", "Part 4: every winter Kedarnath closes and the deity's panchmukhi doli travels down to the Omkareshwar temple at Ukhimath; the reopening date is announced on Mahashivratri."),
  ("Badrinath, Uttarakhand", "Part 5 finale: Badrinath's chief priest (Rawal) is traditionally a Namboodiri Brahmin from Kerala - a tradition linked to Adi Shankaracharya; the north-south bond in one temple."),
 ]),
 ("शक्तिपीठ: जहाँ गिरे सती के अंग", [
  ("Shakti Peethas (Sati katha)", "Part 1: the katha of Sati, Daksha's yagya and Shiva carrying her body; where parts fell became Shakti Peethas; lists differ - 51, 52 or 108 - say so honestly."),
  ("Kamakhya, Guwahati, Assam", "Part 2: Kamakhya on Nilachal hill has no idol in the sanctum; a natural stone kept moist by an underground spring is worshipped as the goddess."),
  ("Jwalamukhi, Kangra, Himachal Pradesh", "Part 3: at Jwalamukhi there is no idol - flames burning from cracks in the rock (natural gas) are worshipped, devotees name them after forms of the Devi; say clearly the flames come from gas, faith is in the Devi."),
  ("Kalighat, Kolkata, West Bengal", "Part 4: Kalighat is revered as the Peetha where Sati's toe fell (belief); the present temple dates to 1809, built with the support of the Sabarna Roy Choudhury family."),
  ("Ambaji, Banaskantha, Gujarat", "Part 5 finale: at Ambaji there is no idol; a sacred Visa Yantra is worshipped, and tradition says it is not to be photographed or looked at directly - priests reportedly worship it with eyes covered."),
 ]),
 ("रहस्यमयी गुफा मंदिर", [
  ("Amarnath Cave, Jammu & Kashmir", "Part 1: the Amarnath ice lingam is a natural ice stalagmite that grows and shrinks with the season; devotees worship it as Shiva - nature and faith side by side."),
  ("Vaishno Devi, Trikuta, Jammu & Kashmir", "Part 2: inside the Vaishno Devi cave there is no carved idol - three natural rock forms (pindis) are worshipped as Mahakali, Mahalakshmi and Mahasaraswati."),
  ("Patal Bhuvaneshwar, Pithoragarh, Uttarakhand", "Part 3: Patal Bhuvaneshwar is a limestone cave reached by narrow steps down into the earth; devotees see natural rock formations as gods and the Sheshnag (belief)."),
  ("Badami Cave Temples, Karnataka", "Part 4: Badami's 6th-century Chalukya cave temples cut into red sandstone, including the famous 18-armed dancing Shiva (Nataraja) in Cave 1."),
  ("Elephanta Caves, Maharashtra", "Part 5 finale: on an island off Mumbai, the Elephanta caves hold the huge three-faced Sadashiva sculpture; UNESCO World Heritage since 1987."),
 ]),
 ("समुद्र किनारे के मंदिर", [
  ("Stambheshwar Mahadev, Kavi Kamboi, Gujarat", "Part 1: a Shiva temple that disappears into the sea - Stambheshwar Mahadev is submerged at high tide and reappears at low tide every day; tide timing is the plain reason, the darshan still feels miraculous."),
  ("Kanyakumari Bhagavathy Amman, Tamil Nadu", "Part 2: the temple's eastern sea-facing door stays shut except on special days; the katha says the glow of the goddess's nose-ring once misled ships into thinking it was a lighthouse (told as katha)."),
  ("Murudeshwar, Karnataka", "Part 3: Murudeshwar on Kanduka hill by the Arabian Sea, known for its giant seated Shiva statue and a very tall gopuram with a lift to the top."),
  ("Koneswaram, Trincomalee, Sri Lanka", "Part 4: Koneswaram stands on Swami Rock, a cliff over the Indian Ocean in Sri Lanka, and is praised in the Tamil Tevaram hymns."),
  ("Tanah Lot, Bali, Indonesia", "Part 5 finale: Tanah Lot sits on a rock in the sea, reachable on foot only at low tide; Balinese belief says sea snakes at its base guard the temple."),
 ]),
 ("दक्षिण के महान मंदिर", [
  ("Brihadeeswarar Temple, Thanjavur, Tamil Nadu", "Part 1: built by Chola king Rajaraja I and completed around 1010 CE in granite; it celebrated its 1000th year in 2010. Hook: 'एक हज़ार साल… और आज भी पूजा'."),
  ("Meenakshi Amman Temple, Madurai, Tamil Nadu", "Part 2: the 'hall of thousand pillars' at Madurai actually has 985 carved pillars and now houses the temple art museum."),
  ("Ranganathaswamy Temple, Srirangam, Tamil Nadu", "Part 3: Srirangam is ringed by seven concentric walls (prakaras) - shops, homes and streets sit inside the temple itself."),
  ("Nataraja Temple, Chidambaram, Tamil Nadu", "Part 4: the 'Chidambara Rahasyam' - behind a curtain is an empty space with a golden garland, worshipped as formless Shiva (space/akasha)."),
  ("Padmanabhaswamy Temple, Thiruvananthapuram, Kerala", "Part 5 finale: the reclining Vishnu is so long that devotees see him through three doors - face, navel (with Brahma) and feet."),
 ]),
 ("मंदिर वास्तुकला के रहस्य", [
  ("Temple styles: Nagara, Dravida, Vesara", "Part 1: how to tell the three temple styles at a glance - curved Nagara shikhara (north), stepped Dravida vimana (south), and the mixed Vesara (Deccan)."),
  ("Garbhagriha", "Part 2: why the sanctum (garbhagriha, 'womb-house') is small and dark - its meaning in temple texts, no pseudo-science."),
  ("Gopuram", "Part 3: why later south Indian gateway towers (gopurams) became taller than the sanctum tower - a Vijayanagara and Nayaka-era development."),
  ("Amalaka and Kalasha", "Part 4: the ribbed stone disc (amalaka) and kalash on top of north Indian shikharas - what they are named after and what they symbolise."),
  ("Vastu Purusha Mandala", "Part 5 finale: a temple as a journey - gate, dhvajastambha, vahana facing the deity, mandapa, sanctum - laid out on the Vastu Purusha mandala grid."),
 ]),
],
8: [
 ("महाबलीपुरम: पत्थरों का शहर", [
  ("Shore Temple, Mamallapuram, Tamil Nadu", "Part 1: the Shore Temple, built in the early 8th century under Pallava king Rajasimha, one of the oldest structural stone temples of south India, facing the sea; UNESCO 1984."),
  ("Pancha Rathas, Mamallapuram", "Part 2: five chariot-shaped temples, each cut from rock; they are called after the Pandavas and Draupadi, but those names were given much later."),
  ("Arjuna's Penance, Mamallapuram", "Part 3: one of the world's largest open-air rock reliefs; scholars still debate whether it shows Arjuna's tapasya or the descent of the Ganga - present both."),
  ("Varaha & Mahishasuramardini caves, Mamallapuram", "Part 4: inside the small cave temples - Vishnu as Varaha lifting the earth, and Durga fighting Mahishasura - carved panels."),
  ("Unfinished monuments, Mamallapuram", "Part 5 finale: the half-carved rocks left at Mamallapuram show step by step how Pallava sculptors worked - like a stone workshop frozen in time."),
 ]),
 ("सूर्य मंदिरों की कहानी", [
  ("Konark Sun Temple, Odisha", "Part 1: Konark (13th c., Narasimhadeva I, UNESCO 1984) is shaped as the Sun's chariot with 24 carved wheels; some wheels work as sundials."),
  ("Modhera Sun Temple, Gujarat", "Part 2: Modhera (early 11th c., Chaulukya/Solanki king Bhima I); it is said that on the equinoxes the first sunrays reached the sanctum - say 'कहा जाता है'; no worship in sanctum today."),
  ("Martand Sun Temple, Anantnag, Jammu & Kashmir", "Part 3: the 8th-century Martand temple on a plateau in Kashmir, linked to king Lalitaditya Muktapida; today an ASI-protected ruin. No blame framing."),
  ("Katarmal Sun Temple, Almora, Uttarakhand", "Part 4: Katarmal, a centuries-old sun temple high in the Kumaon hills, with dozens of small shrines around the main one; ASI protected."),
  ("Arasavalli Sun Temple, Srikakulam, Andhra Pradesh", "Part 5 finale: at Arasavalli, devotees gather on certain days of the year when the sunrays fall directly on the deity's feet (documented local festival dates; say approximate)."),
 ]),
 ("हम्पी: विजयनगर के मंदिर", [
  ("Virupaksha Temple, Hampi, Karnataka", "Part 1: Virupaksha is still a living temple; worship here predates the Vijayanagara empire; katha of Pampa (Parvati) marrying Virupaksha (Shiva)."),
  ("Vittala Temple, Hampi", "Part 2: the 'musical pillars' of Vittala - slender stone columns that ring with different notes when struck; tapping is now forbidden to protect them."),
  ("Stone Chariot, Vittala Temple, Hampi", "Part 3: the stone chariot is actually a Garuda shrine shaped like a ratha; it appears on the back of India's ₹50 note (2017 series)."),
  ("Lakshmi Narasimha (Ugra Narasimha), Hampi", "Part 4: the giant monolithic Narasimha statue, carved in 1528 in Krishnadevaraya's reign; the belt holding his legs and the missing Lakshmi figure."),
  ("Hazara Rama Temple, Hampi", "Part 5 finale: the royal temple whose outer walls narrate the Ramayana in hundreds of panels - read the walls like a comic strip."),
 ]),
 ("हिमालय के ऊँचे मंदिर", [
  ("Tungnath, Rudraprayag, Uttarakhand", "Part 1: Tungnath, at about 3,680 m, is described as the highest Shiva temple in the world."),
  ("Jageshwar Temples, Almora, Uttarakhand", "Part 2: Jageshwar - a cluster of over 100 stone temples inside a deodar forest, protected by the ASI."),
  ("Hidimba Devi Temple, Manali, Himachal Pradesh", "Part 3: a wooden pagoda-style temple built in 1553 by Raja Bahadur Singh around a natural rock where Hidimba is believed to have meditated."),
  ("Bhimakali Temple, Sarahan, Himachal Pradesh", "Part 4: Bhimakali is built in kath-kuni style - alternating layers of wood and stone without mortar, a Himalayan building method known to cope with earthquakes."),
  ("Triloknath Temple, Lahaul, Himachal Pradesh", "Part 5 finale: at Triloknath the same deity is worshipped by Hindus as Shiva and by Buddhists as Avalokiteshvara - one shrine, two traditions in harmony."),
 ]),
 ("खजुराहो: पत्थरों में कविता", [
  ("Kandariya Mahadeva, Khajuraho, Madhya Pradesh", "Part 1: Kandariya Mahadeva's rising cluster of spires is designed to look like the peaks of Mount Kailash."),
  ("Khajuraho Group of Monuments", "Part 2: most of Khajuraho's thousands of carvings show daily life - music, dance, war, farming, gods; dispel the one-sided image, family-friendly wording."),
  ("Lakshmana Temple, Khajuraho", "Part 3: the Lakshmana temple houses a three-headed Vaikuntha Vishnu, and an inscription there dates to 954 CE."),
  ("Matangeshwar Temple, Khajuraho", "Part 4: among the Khajuraho temples Matangeshwar is the one still in active worship, with a large linga."),
  ("Chausath Yogini Temple, Khajuraho", "Part 5 finale: Khajuraho's Chausath Yogini temple, among the oldest at the site, is built of granite and is rectangular, unlike most yogini temples which are circular."),
 ]),
 ("समंदर पार के हिंदू मंदिर", [
  ("Pashupatinath, Kathmandu, Nepal", "Part 1: the main priests (Bhattas) of Pashupatinath have for centuries traditionally come from Karnataka in south India, trained in the Sringeri tradition."),
  ("Muktinath, Mustang, Nepal", "Part 2: at Muktinath, at about 3,700 m, pilgrims bathe under 108 water spouts shaped as cow heads, in icy water."),
  ("Prambanan, Java, Indonesia", "Part 3: Prambanan (9th century, UNESCO) has three main shrines for Brahma, Vishnu and Shiva; its walls carry Ramayana reliefs and a Ramayana ballet is staged nearby."),
  ("Besakih, Bali, Indonesia", "Part 4: Besakih, the 'mother temple' of Bali on the slopes of Mount Agung; it is said the 1963 eruption's lava flow stopped short of the main temple - frame as 'कहा जाता है'."),
  ("Nallur Kandaswamy Temple, Jaffna, Sri Lanka", "Part 5 finale: at Nallur, Murugan is worshipped in the form of his vel (spear) as the main symbol; its annual festival lasts about 25 days. Month-end follow line."),
 ]),
],
}

# ---------------- TEMPLE COLLECTION #1..30 ----------------
TEMPLES = [
 ("Karni Mata Temple, Deshnok, Rajasthan", "मंदिर #1: thousands of rats (kabbas) live in the temple and are fed as sacred; seeing a rare white rat is believed to be especially lucky."),
 ("Umananda Temple, Peacock Island, Assam", "मंदिर #2: a Shiva temple on Umananda (Peacock) Island in the Brahmaputra at Guwahati, one of the smallest inhabited river islands; reached by boat."),
 ("Ram Raja Temple, Orchha, Madhya Pradesh", "मंदिर #3: here Rama is worshipped as a king, and police give him a guard of honour (salute) daily; legend of Queen Ganesh Kunwari bringing the idol from Ayodhya."),
 ("Sri Kurmam Temple, Andhra Pradesh", "मंदिर #4: Sri Kurmam is one of the very few temples in India where Vishnu is worshipped in his tortoise (Kurma) form."),
 ("Raghunath Temple, Jammu", "मंदिर #5: the Raghunath temple complex in Jammu, built in the 19th century by Maharaja Gulab Singh and completed by Ranbir Singh, is known for its many shrines and shaligrams."),
 ("Dakshineswar Kali Temple, Kolkata", "मंदिर #6: built in 1855 by Rani Rashmoni on the Hooghly; the temple where Sri Ramakrishna served as priest."),
 ("Dwarkadhish Temple, Dwarka, Gujarat", "मंदिर #7: the Jagat Mandir with a five-storey structure on 72 pillars; its large flag is changed several times a day by a set family tradition."),
 ("Tripura Sundari Temple, Udaipur, Tripura", "मंदिर #8: the hill is said to be shaped like a tortoise's back, so the shrine is called Kurma Peetha; one of the Shakti Peethas of the northeast."),
 ("Janaki Mandir, Janakpur, Nepal", "मंदिर #9: the white marble Janaki Mandir (completed 1910) built by Queen Vrisha Bhanu of Tikamgarh; called Nau Lakha Mandir after its reported cost of nine lakh."),
 ("Ananthapura Lake Temple, Kasaragod, Kerala", "मंदिर #10: the only lake temple in Kerala; a crocodile named Babiya lived in the lake for decades and was believed to guard it; Babiya died in 2022 (news reports)."),
 ("Naina Devi Temple, Bilaspur, Himachal Pradesh", "मंदिर #11: a hilltop Shakti Peetha above Gobind Sagar lake, where tradition holds Sati's eyes fell; reached by steps or ropeway."),
 ("Vishnupad Temple, Gaya, Bihar", "मंदिर #12: worship centres on a footprint of Vishnu marked in basalt; the present temple was rebuilt by Ahilyabai Holkar in 1787; site of pind daan."),
 ("Siddhivinayak Temple, Mumbai", "मंदिर #13: built in 1801 by Laxman Vithu and Deubai Patil; the Ganesha idol's trunk turns to the right, considered especially powerful by devotees."),
 ("Kailasanathar Temple, Kanchipuram, Tamil Nadu", "मंदिर #14: Pallava king Rajasimha's early 8th-century sandstone temple, the oldest structural temple in Kanchipuram, ringed by small shrine cells."),
 ("Shri Govindaji Temple, Imphal, Manipur", "मंदिर #15: the royal Vaishnav temple of Manipur, centre of the Manipuri Raas Leela dance tradition."),
 ("Banteay Srei, Cambodia", "मंदिर #16: a 10th-century Shiva temple of fine pink sandstone, called the 'citadel of women' for its delicate carvings."),
 ("Chennakeshava Temple, Belur, Karnataka", "मंदिर #17: built in 1117 CE by Hoysala king Vishnuvardhana; famous for its madanika (celestial dancer) bracket figures; UNESCO Hoysala sites 2023."),
 ("Mahasu Devta Temple, Hanol, Uttarakhand", "मंदिर #18: the wooden-stone temple of Mahasu Devta, revered as the god of justice by the people of Jaunsar-Bawar."),
 ("Eklingji Temple, Kailashpuri, Rajasthan", "मंदिर #19: the Maharanas of Mewar traditionally ruled as 'diwan' (regent) of Eklingji (Shiva), considering him the true king."),
 ("Pura Luhur Uluwatu, Bali, Indonesia", "मंदिर #20: a sea temple on a cliff about 70 m above the Indian Ocean; Kecak dance at sunset; monkeys famous for snatching sunglasses."),
 ("Neelkanth Mahadev, near Rishikesh, Uttarakhand", "मंदिर #21: marks the spot where, by belief, Shiva held the halahal poison in his throat after the ocean churning; heavy kanwar crowds in Shravan."),
 ("Mukteshwar Temple, Bhubaneswar, Odisha", "मंदिर #22: a small 10th-century Kalinga temple called the 'gem of Odishan architecture', known for its carved arched torana gateway."),
 ("Munneswaram Temple, Chilaw, Sri Lanka", "मंदिर #23: an ancient Shiva temple linked in local tradition to the Ramayana; its annual festival draws huge crowds."),
 ("Sarangapani Temple, Kumbakonam, Tamil Nadu", "मंदिर #24: its sanctum is designed as a chariot drawn by horses and elephants; one of the Divya Desams praised by the Alvars."),
 ("Hayagriva Madhava Temple, Hajo, Assam", "मंदिर #25: on Monikut hill at Hajo; revered by Hindus as Vishnu and by some Buddhists as a place linked to the Buddha - shared sacred site."),
 ("Maihar Sharda Devi Temple, Satna, Madhya Pradesh", "मंदिर #26: on Trikuta hill, reached by about 1,000+ steps or ropeway; the legend of warrior Alha said to still worship first at dawn (belief)."),
 ("Tulja Bhavani Temple, Tuljapur, Maharashtra", "मंदिर #27: family deity of Chhatrapati Shivaji Maharaj; legend that the goddess gave him the Bhavani sword (told as legend)."),
 ("Changu Narayan Temple, Bhaktapur, Nepal", "मंदिर #28: considered the oldest temple in the Kathmandu Valley; a Licchavi inscription there dates to 464 CE; part of the Kathmandu Valley UNESCO site."),
 ("Kukke Subramanya Temple, Karnataka", "मंदिर #29: Murugan worshipped as protector of serpents (Vasuki); famous for sarpa samskara rituals in the Western Ghats forest."),
 ("Mundeshwari Temple, Kaimur, Bihar", "मंदिर #30: an octagonal stone temple, ASI-protected, considered among the oldest functioning temples in India; offering is bloodless - rice is sprinkled on a goat which is then set free."),
]

FACTS = [
 ("Brihadeeswarar Temple, Thanjavur", "क्या आप जानते हैं? Rajaraja Chola's inscriptions on the temple walls list the names of about 400 temple dancers and many musicians and staff, with what each was paid."),
 ("Ellora Caves, Maharashtra", "क्या आप जानते हैं? Ellora has Buddhist, Hindu and Jain caves side by side, carved over centuries - a single cliff with three faiths."),
 ("Angkor Wat, Cambodia", "क्या आप जानते हैं? Cambodia's national flag carries the image of a Hindu-origin temple, Angkor Wat."),
 ("Konark Sun Temple, Odisha", "क्या आप जानते हैं? European sailors called Konark the 'Black Pagoda' and used it as a navigation landmark, while Puri was the 'White Pagoda'."),
 ("Ramappa Temple, Palampet, Telangana", "क्या आप जानते हैं? Ramappa (UNESCO 2021) is named after its chief sculptor Ramappa, not after the deity - very rare in India."),
 ("Kashi Vishwanath, Varanasi", "क्या आप जानते हैं? The gold plating on Kashi Vishwanath's spire was donated by Maharaja Ranjit Singh."),
 ("Keshava Temple, Somanathapura, Karnataka", "क्या आप जानते हैं? Hoysala temples like Somanathapura stand on star-shaped raised platforms (jagati), which also serve as the circumambulation path."),
 ("Lingaraj Temple, Bhubaneswar", "क्या आप जानते हैं? At Lingaraj the deity is worshipped as Harihara - Shiva and Vishnu in one form."),
 ("Durga Temple, Aihole, Karnataka", "क्या आप जानते हैं? Aihole's 'Durga temple' is not named after goddess Durga - the name comes from 'durg' (fort); its plan is apsidal (rounded back)."),
 ("Pattadakal, Karnataka", "क्या आप जानते हैं? At Pattadakal (UNESCO) northern Nagara and southern Dravida style temples stand side by side in one complex."),
 ("Gangaikonda Cholapuram, Tamil Nadu", "क्या आप जानते हैं? Rajendra Chola I built Gangaikonda Cholapuram and its great temple to mark his northern expedition to the Ganga - the name means 'the city of the one who took the Ganga'."),
 ("Ranganathaswamy Temple, Srirangam", "क्या आप जानते हैं? Srirangam's 13-tier Rajagopuram was completed only in 1987, centuries after the temple, and is among the tallest temple towers in Asia."),
 ("Swaminarayan Akshardham, Delhi", "क्या आप जानते हैं? Delhi's Akshardham entered the Guinness World Records in 2007 as the world's largest comprehensive Hindu temple."),
 ("Masroor Rock-cut Temples, Kangra, Himachal Pradesh", "क्या आप जानते हैं? Himachal has its own monolithic rock-cut temple complex at Masroor, carved from a single sandstone ridge - often called the 'Himalayan Ellora'."),
 ("Shivadol, Sivasagar, Assam", "क्या आप जानते हैं? Shivadol, built in 1734 by Ahom queen Ambika, is counted among the tallest Shiva temples in India."),
 ("Bishnupur Terracotta Temples, West Bengal", "क्या आप जानते हैं? Bengal had little stone, so the Malla kings of Bishnupur built temples of brick covered in terracotta tiles telling Ramayana and Krishna stories."),
 ("Kalighat, Kolkata", "क्या आप जानते हैं? A whole painting style - Kalighat Pat - was born among artists selling pictures to pilgrims near the Kalighat temple in the 19th century."),
 ("Dashavatara Temple, Deogarh, Uttar Pradesh", "क्या आप जानते हैं? The Gupta-era Dashavatara temple at Deogarh (around 6th century) is one of the earliest surviving stone Hindu temples in north India, with a famous Vishnu on Sheshnag panel."),
 ("Bhitargaon Temple, Kanpur, Uttar Pradesh", "क्या आप जानते हैं? The Gupta-era Bhitargaon temple is one of the oldest surviving brick temples in India with a tall shikhara."),
 ("Laxminarayan Temple (Birla Mandir), Delhi", "क्या आप जानते हैं? Delhi's Birla Mandir was inaugurated by Mahatma Gandhi in 1939, who agreed on the condition that people of all castes be allowed in."),
 ("Undavalli Caves, Andhra Pradesh", "क्या आप जानते हैं? At Undavalli near Vijayawada a huge reclining Vishnu is carved from a single block of rock inside a multi-storey cave."),
 ("Navagraha Temples, Kumbakonam region, Tamil Nadu", "क्या आप जानते हैं? Around Kumbakonam there is a temple for each of the nine planets (navagraha), and pilgrims visit all nine in one circuit."),
 ("Chausath Yogini Temple, Hirapur, Odisha", "क्या आप जानते हैं? The Hirapur yogini temple is circular and has no roof - open to the sky - with 64 yogini figures in niches on the inner wall."),
 ("Bateshwar Temples, Morena, Madhya Pradesh", "क्या आप जानते हैं? The ASI rebuilt dozens of collapsed 8th-10th century temples at Bateshwar from scattered stones, piece by piece, like a giant jigsaw."),
 ("Sripuram Golden Temple, Vellore, Tamil Nadu", "क्या आप जानते हैं? The Sripuram Lakshmi Narayani temple, consecrated in 2007, is covered in gold, inside a star-shaped path."),
 ("Sas-Bahu Temples, Gwalior Fort", "क्या आप जानते हैं? The 'Sas-Bahu' temples at Gwalior have nothing to do with mother- and daughter-in-law - the name comes from 'Sahastrabahu' (thousand-armed Vishnu)."),
 ("Bhojeshwar Temple, Bhojpur, Madhya Pradesh", "क्या आप जानते हैं? The unfinished 11th-century Bhojeshwar temple has a giant linga, and its construction drawings are engraved on the nearby rocks - an ancient blueprint."),
 ("Vettuvan Koil, Kazhugumalai, Tamil Nadu", "क्या आप जानते हैं? Vettuvan Koil is an unfinished 8th-century Pandya monolithic temple cut down into a hillside, like a small south Indian Kailasa."),
 ("Airavatesvara Temple, Darasuram, Tamil Nadu", "क्या आप जानते हैं? Darasuram's Airavatesvara is the third of the 'Great Living Chola Temples' on the UNESCO list, alongside Thanjavur and Gangaikonda Cholapuram."),
 ("Kalinga temple architecture, Odisha", "क्या आप जानते हैं? In Odisha's temple tradition, parts of a temple tower are named like a human body - pada (foot), jangha (shin), gandi (torso), mastaka (head)."),
]

# quiz: (temple, question, options, answer)
QUIZ = [
 ("Hampi, Karnataka", "हम्पी किस नदी के किनारे बसा है?", "A) कावेरी B) तुंगभद्रा C) गोदावरी", "B) तुंगभद्रा"),
 ("Vaishno Devi, Jammu & Kashmir", "वैष्णो देवी की गुफा किस पर्वत पर है?", "A) त्रिकूट B) नीलाचल C) सह्याद्रि", "A) त्रिकूट"),
 ("Ramanathaswamy, Rameswaram", "रामेश्वरम मंदिर किस द्वीप पर है?", "A) पंबन B) सागर द्वीप C) माजुली", "A) पंबन"),
 ("Tirumala Venkateswara, Andhra Pradesh", "तिरुमला को कितनी पहाड़ियों का धाम कहा जाता है?", "A) पाँच B) सात C) नौ", "B) सात (सप्तगिरि)"),
 ("Pashupatinath, Nepal", "पशुपतिनाथ मंदिर किस नदी के किनारे है?", "A) बागमती B) गंडकी C) कोसी", "A) बागमती"),
 ("Lepakshi, Andhra Pradesh", "लेपाक्षी में एक ही पत्थर से बनी विशाल मूर्ति किसकी है?", "A) हाथी B) नंदी C) सिंह", "B) नंदी"),
 ("Jagannath Temple, Puri", "पुरी रथ यात्रा में भगवान जगन्नाथ के रथ का नाम क्या है?", "A) नंदिघोष B) तालध्वज C) दर्पदलन", "A) नंदिघोष"),
 ("Meenakshi Amman Temple, Madurai", "मदुरै के मीनाक्षी मंदिर में कितने गोपुरम हैं?", "A) 4 B) 9 C) 14", "C) 14"),
 ("Mahakaleshwar, Ujjain", "12 ज्योतिर्लिंगों में कौन सा दक्षिणमुखी (दक्षिण की ओर मुख वाला) माना जाता है?", "A) महाकालेश्वर B) सोमनाथ C) केदारनाथ", "A) महाकालेश्वर"),
 ("Badrinath, Uttarakhand", "बद्रीनाथ धाम किस नदी के किनारे है?", "A) भागीरथी B) अलकनंदा C) मंदाकिनी", "B) अलकनंदा"),
 ("Khajuraho, Madhya Pradesh", "खजुराहो के मंदिर किस राज्य में हैं?", "A) राजस्थान B) मध्य प्रदेश C) ओडिशा", "B) मध्य प्रदेश"),
 ("Jwalamukhi, Himachal Pradesh", "ज्वालामुखी देवी मंदिर किस राज्य में है?", "A) हिमाचल प्रदेश B) उत्तराखंड C) असम", "A) हिमाचल प्रदेश"),
 ("Ashtavinayak, Maharashtra", "महाराष्ट्र के गणपति के आठ प्रसिद्ध मंदिरों को क्या कहते हैं?", "A) अष्टविनायक B) अष्टलक्ष्मी C) नवग्रह", "A) अष्टविनायक"),
 ("Kataragama, Sri Lanka", "श्रीलंका के कतरगामा मंदिर में मुख्य रूप से किनकी पूजा होती है?", "A) गणेश B) मुरुगन (स्कंद) C) हनुमान", "B) मुरुगन (स्कंद)"),
 ("Bali, Indonesia", "इंडोनेशिया के किस द्वीप पर ज़्यादातर लोग हिंदू धर्म मानते हैं?", "A) जावा B) बाली C) सुमात्रा", "B) बाली"),
 ("Jagannath Temple, Puri", "पुरी में जगन्नाथ जी के साथ और कौन विराजते हैं?", "A) राम-सीता B) बलभद्र-सुभद्रा C) राधा-रुक्मिणी", "B) बलभद्र और सुभद्रा"),
 ("Shiva worship (bilva)", "शिव जी को चढ़ाए जाने वाले बेलपत्र में आमतौर पर कितनी पत्तियाँ होती हैं?", "A) दो B) तीन C) पाँच", "B) तीन"),
 ("Ellora Caves, Maharashtra", "एलोरा में कुल कितनी मुख्य गुफाएँ गिनी जाती हैं?", "A) 12 B) 34 C) 64", "B) 34"),
 ("Somnath, Gujarat", "सोमनाथ मंदिर किस समुद्र के किनारे है?", "A) अरब सागर B) बंगाल की खाड़ी C) हिंद महासागर", "A) अरब सागर"),
 ("Akshardham, Delhi", "दिल्ली का अक्षरधाम मंदिर किस नदी के किनारे है?", "A) गंगा B) यमुना C) सरस्वती", "B) यमुना"),
 ("Trimbakeshwar, Nashik", "त्र्यंबकेश्वर के पास ब्रह्मगिरि से कौन सी नदी निकलती है?", "A) गोदावरी B) कृष्णा C) नर्मदा", "A) गोदावरी"),
 ("Vitthal Temple, Pandharpur", "पंढरपुर का विट्ठल मंदिर किस नदी के किनारे है, जिसे वहाँ चंद्रभागा कहते हैं?", "A) भीमा B) ताप्ती C) तुंगभद्रा", "A) भीमा (चंद्रभागा)"),
 ("Meenakshi Amman Temple, Madurai", "मदुरै शहर किस नदी के किनारे बसा है?", "A) वैगई B) कावेरी C) पेरियार", "A) वैगई"),
 ("Mahakaleshwar, Ujjain", "उज्जैन में लगने वाले कुंभ को क्या कहते हैं?", "A) सिंहस्थ B) अर्धकुंभ C) माघ मेला", "A) सिंहस्थ"),
 ("Kanchipuram, Tamil Nadu", "किस शहर को 'हज़ार मंदिरों का शहर' कहा जाता है?", "A) कांचीपुरम B) मदुरै C) पुरी", "A) कांचीपुरम"),
 ("Pushkar, Rajasthan", "पुष्कर मेले में किस पशु का मेला सबसे प्रसिद्ध है?", "A) हाथी B) ऊँट C) घोड़ा", "B) ऊँट"),
 ("Srikalahasti, Andhra Pradesh", "पंचभूत स्थलों में श्रीकालहस्ती किस तत्व का प्रतीक है?", "A) जल B) वायु C) अग्नि", "B) वायु"),
 ("Jambukeswarar, Thiruvanaikaval, Tamil Nadu", "पंचभूत स्थलों में जम्बुकेश्वर (तिरुवानैकवल) किस तत्व का प्रतीक है?", "A) जल B) पृथ्वी C) आकाश", "A) जल"),
 ("Arunachaleswarar, Tiruvannamalai, Tamil Nadu", "पंचभूत स्थलों में तिरुवन्नामलै किस तत्व का प्रतीक है?", "A) वायु B) अग्नि C) जल", "B) अग्नि"),
 ("Ekambareswarar, Kanchipuram, Tamil Nadu", "पंचभूत स्थलों में एकाम्बरेश्वर (कांचीपुरम) किस तत्व का प्रतीक है?", "A) पृथ्वी B) आकाश C) वायु", "A) पृथ्वी"),
]

LEGENDS = [
 ("Tirumala Venkateswara, Andhra Pradesh", "कथा: Venkateswara took a huge loan from Kubera for his wedding to Padmavati; devotees believe their offerings help repay it till Kali Yuga ends."),
 ("Meenakshi Amman Temple, Madurai", "कथा: princess Meenakshi, born from a yagya fire, conquered every direction until she met Shiva on Kailash and became his bride as Sundareswarar."),
 ("Guruvayur Temple, Kerala", "कथा: the idol worshipped by Krishna's family was saved from Dwarka's flood by Guru (Brihaspati) and Vayu, who installed it here - hence 'Guru-vayur'."),
 ("Vitthal Temple, Pandharpur, Maharashtra", "कथा: devotee Pundalik, busy serving his parents, threw a brick for Vitthal to stand on and wait - and Vitthal still stands on that brick, hands on hips."),
 ("Kal Bhairav Temple, Varanasi", "कथा: Kal Bhairav cut off Brahma's fifth head, wandered with it until it fell at Kashi; he became Kashi's kotwal (guardian), whose permission devotees seek."),
 ("Panch Kedar, Uttarakhand", "कथा: Shiva hid from the Pandavas as a bull; when Bhima caught him, the bull's parts appeared at five places - the Panch Kedar."),
 ("Jagannath Temple, Puri", "कथा: King Indradyumna's carpenter (Vishwakarma in disguise) asked not to be disturbed for 21 days; the door was opened early, so the idols remained 'unfinished'."),
 ("Mahabaleshwar Temple, Gokarna, Karnataka", "कथा: Ravana carried Shiva's Atmalinga from Kailash; a boy (Ganesha) set it down at Gokarna and it could never be lifted again."),
 ("Chamundeshwari Temple, Mysuru, Karnataka", "कथा: goddess Chamundi slew the buffalo-demon Mahishasura on this hill - the city Mysuru is believed to take its name from him."),
 ("Sabarimala, Kerala", "कथा: young Manikandan (Ayyappa) went into the forest to fetch tigress milk for the queen's 'illness' and returned riding a tigress."),
 ("Brahma Temple, Pushkar, Rajasthan", "कथा: Brahma performed a yagya at Pushkar without his wife Savitri; her curse is why Brahma is so rarely worshipped - and Savitri's own temple stands on the hill above."),
 ("Ramanathaswamy, Rameswaram", "कथा: Hanuman went to Kailash to bring a linga but was late; Sita made one of sand; Rama ordered that Hanuman's linga be worshipped first, which is still the custom."),
 ("Shrinathji Temple, Nathdwara, Rajasthan", "कथा: the chariot carrying Shrinathji's idol got stuck in mud at Sihad village and would not move - taken as the Lord's wish to stay, so the temple was built there."),
 ("Sri Krishna Temple, Udupi, Karnataka", "कथा: the poet-saint Kanakadasa was not allowed inside, so he prayed outside; the wall cracked and Krishna turned to face him - devotees still look through 'Kanakana Kindi'."),
 ("Srikalahasti Temple, Andhra Pradesh", "कथा: a spider (Sri), a serpent (Kala) and an elephant (Hasti) each worshipped the linga in their own way and won moksha - hence the name Sri-Kala-Hasti."),
 ("Ekambareswarar Temple, Kanchipuram", "कथा: Parvati made a linga of sand under a mango tree; when a flood came she hugged it to save it - the ancient mango tree in the temple is linked to this story."),
 ("Thillai Kali / Nataraja, Chidambaram", "कथा: the dance contest between Shiva and Kali at Thillai; Shiva won by lifting his leg high (Urdhva Tandava), a pose Kali would not attempt."),
 ("Konark Sun Temple, Odisha", "कथा: Krishna's son Samba, cursed with leprosy, worshipped the Sun for 12 years near Konark and was cured - the legend behind Sun worship here."),
 ("Lepakshi Veerabhadra Temple, Andhra Pradesh", "कथा: the wounded bird Jatayu fell here fighting Ravana; Rama said 'ले पक्षी' (rise, O bird) - giving the place its name (folk etymology)."),
 ("Anjanadri Hill, Hampi (Kishkindha)", "कथा: devotees believe Anjanadri hill near Hampi is the birthplace of Hanuman in Kishkindha; mention gently that other places also hold this belief."),
 ("Bet Dwarka, Gujarat", "कथा: Sudama brought a handful of rice to Krishna at Dwarka; Krishna ate it with joy and Sudama returned home to find his hut a palace - rice is still offered here."),
 ("Thrikkakara Vamana Temple, Kerala", "कथा: King Mahabali gave Vamana three steps of land; Vamana's third step sent him to the netherworld, and Onam celebrates his yearly visit - Thrikkakara is the temple of Vamana."),
 ("Prambanan, Java, Indonesia", "कथा: Javanese legend of princess Roro Jonggrang who asked a suitor to build 1000 temples in one night; tricked, he cursed her into stone - the statue of Durga inside (told clearly as legend)."),
 ("Pashupatinath, Kathmandu, Nepal", "कथा: Shiva once lived in the forest by the Bagmati as a deer; when the gods caught him by the horn it broke, and the broken horn became the linga."),
 ("Manikarnika Ghat, Varanasi", "कथा: Parvati's (or Shiva's) earring (manikarnika) fell into a pool dug by Vishnu here, giving the ghat its name."),
 ("Narmada Udgam Temple, Amarkantak, Madhya Pradesh", "कथा: the river Narmada is believed to be born from Shiva's sweat during tapasya - a river so holy that devotees walk the full Narmada parikrama."),
 ("Mookambika Temple, Kollur, Karnataka", "कथा: Adi Shankaracharya was taking the Devi to Kerala on the condition he never look back; when her anklets fell silent he turned - and she stayed at Kollur."),
 ("Har Ki Pauri (Brahmakund), Haridwar", "कथा: drops of amrit from the ocean churning fell at four places - Haridwar, Prayagraj, Ujjain and Nashik - which is why the Kumbh rotates among them."),
 ("Kanyakumari Bhagavathy Amman, Tamil Nadu", "कथा: Devi Kanyakumari waited for Shiva for their wedding at midnight; a rooster's false crow made him turn back, and the uncooked wedding rice turned into the coloured sand of the shore."),
 ("Rockfort Ucchi Pillayar, Tiruchirappalli", "कथा: Vibhishana was carrying the Ranganatha idol to Lanka; a boy (Ganesha) set it down at Srirangam, then fled to the top of the Rockfort hill - where Ucchi Pillayar sits today."),
]

RITUALS = [
 ("Mahakaleshwar, Ujjain", "Bhasma Aarti at dawn - Mahakal is adorned with sacred ash; the belief behind it and the rule that worshippers follow a dress code for the aarti."),
 ("Kal Bhairav Temple, Ujjain", "Liquor is offered to Kal Bhairav as prasad, part of the tantric tradition of worship; respectful, explain the belief, no 'mystery drinking' claims."),
 ("Tirumala Venkateswara, Andhra Pradesh", "Tonsure - pilgrims offer their hair to Venkateswara as a sign of giving up ego; the temple auctions the hair and the money goes to the trust."),
 ("Attukal Bhagavathy Temple, Thiruvananthapuram", "Attukal Pongala - lakhs of women cook pongala in pots on the streets of the city for the goddess; listed by Guinness as one of the largest gatherings of women."),
 ("Vadakkunnathan Temple, Thrissur, Kerala", "Thrissur Pooram - caparisoned elephants face off and the 'kudamattam' rapid umbrella change in front of the Vadakkunnathan temple."),
 ("Kamakhya, Guwahati, Assam", "Ambubachi Mela - the temple closes for about three days each June in the belief that the goddess is in her yearly cycle; huge mela when it reopens."),
 ("Sabarimala, Kerala", "Irumudi and the 18 sacred steps (Pathinettam padi) - only pilgrims who observed the 41-day vrat and carry the irumudi bundle on their head climb them."),
 ("Theyyam shrines (kavu), North Malabar, Kerala", "Theyyam - a performer in huge headdress and face paint is believed to become the deity for the duration, and devotees seek blessings from him."),
 ("Banke Bihari Temple, Vrindavan", "At Banke Bihari the curtain in front of the deity is drawn again and again every few moments - by belief, so that devotees are not overwhelmed and the Lord does not leave with them."),
 ("Dashashwamedh Ghat, Varanasi", "The evening Ganga Aarti with large brass lamps by young priests - what each step of the aarti means."),
 ("Mahalakshmi (Ambabai) Temple, Kolhapur", "Kiranotsav - on certain days the setting sun's rays enter the temple and gradually rise from the goddess's feet to her face."),
 ("Simhachalam Varaha Lakshmi Narasimha, Andhra Pradesh", "Chandanotsavam - the deity stays covered in sandalwood paste all year; only on one day (Akshaya Tritiya) is the true form (nijaroopa) shown."),
 ("Batu Caves, Malaysia", "Thaipusam at Batu Caves - devotees carry kavadi up the 272 steps to the Murugan cave temple as a vow."),
 ("Arunachaleswarar Temple, Tiruvannamalai", "Karthigai Deepam - a huge lamp lit atop Arunachala hill, seen for miles, plus the Girivalam walk around the hill on full-moon nights."),
 ("Raghunath ji, Kullu, Himachal Pradesh", "Kullu Dussehra - starts when others end; hundreds of village deities (devtas) are carried in palanquins to meet Raghunath ji for a week."),
 ("Danteshwari Temple, Bastar, Chhattisgarh", "Bastar Dussehra - a festival of about 75 days centred on goddess Danteshwari rather than on Rama's victory; a giant wooden chariot pulled by villagers."),
 ("Chamundeshwari / Mysuru Dasara, Karnataka", "Jamboo Savari - on Vijayadashami the idol of Chamundeshwari is carried on an elephant in a golden howdah through Mysuru."),
 ("Vitthal Temple, Pandharpur", "Pandharpur Wari - lakhs of varkaris walk about 21 days with the palkhis of Sant Dnyaneshwar and Sant Tukaram to reach Vitthal on Ashadhi Ekadashi."),
 ("Aranmula Parthasarathy Temple, Kerala", "Aranmula Vallasadya - a grand feast offered to snake-boat crews, with dozens of dishes, as a vazhipadu (offering) to Krishna."),
 ("Kheer Bhawani Temple, Tulmulla, Kashmir", "Kheer Bhawani Mela - devotees offer milk and kheer into the sacred spring; belief that the spring's changing colour foretells the times ahead."),
 ("Radha Rani Temple, Barsana", "Lathmar Holi - women of Barsana playfully strike the men of Nandgaon with sticks as the men shield themselves, re-enacting Krishna's visit."),
 ("Govardhan / Annakut", "Annakut - the day after Diwali a 'mountain of food' of many dishes is offered to Krishna as Govardhan, recalling his lifting of Govardhan hill."),
 ("Padmanabhaswamy Temple, Thiruvananthapuram", "Arattu procession - twice a year Thiruvananthapuram airport halts flights for about five hours so the deities' procession can cross the runway to the sea (Alpashi and Painkuni)."),
 ("Guruvayur Temple, Kerala", "Aanayottam - the temple elephant race at the start of the Guruvayur festival; the winning elephant gets special temple duties."),
 ("Draupadi Amman temples, Tamil Nadu", "Thimithi - devotees walk across a bed of glowing embers as a vow to Draupadi Amman."),
 ("Deo Surya Mandir, Aurangabad, Bihar", "Chhath at Deo - lakhs gather at the ancient sun temple to offer arghya to the setting and rising sun; belief that the temple faces west, unlike most sun temples."),
 ("Meenakshi Amman Temple, Madurai", "Chithirai festival - the celestial wedding of Meenakshi and Sundareswarar re-enacted, with Alagar (Vishnu) arriving to give away his sister."),
 ("Bhutnath Temple / Mandi Shivratri, Himachal Pradesh", "International Mandi Shivratri fair - over 200 village deities come to Mandi to pay respect to Madhav Rai and Shiva."),
 ("Udupi Sri Krishna Matha, Karnataka", "Paryaya - every two years worship of Udupi Krishna passes to the next of eight mathas in a grand handover ceremony started by Madhvacharya's tradition."),
 ("Adi Kumbeswarar / Mahamaham Tank, Kumbakonam", "Mahamaham - once in 12 years lakhs bathe in the Mahamaham tank at Kumbakonam, believed to hold the waters of all holy rivers that day."),
]

MYTHS = [
 ("Jagannath Temple, Puri", "सच या मिथक? 'The flag always flies against the wind.' What's known: no measurement supports it; coastal sea-land breezes change direction through the day. The truly remarkable fact: servitors climb the spire every evening to change the flag by hand."),
 ("Brihadeeswarar Temple, Thanjavur", "सच या मिथक? 'The vimana casts no shadow at noon.' What's known: it does cast a shadow; the shape of the tower makes the noon shadow fall mostly on its own base. Kind tone."),
 ("Lepakshi Veerabhadra Temple, Andhra Pradesh", "सच या मिथक? 'The hanging pillar floats in the air.' What's known: it is a pillar that does not fully touch the floor at one corner, displaced long ago; the British engineer story is folklore with no record."),
 ("Jagannath Temple, Puri", "सच या मिथक? 'Birds and planes never fly over the temple.' What's known: no study supports it; birds are seen around the temple; there is an official no-fly area for drones/aircraft for safety, which is a rule, not a miracle."),
 ("Kailasa Temple, Ellora", "सच या मिथक? 'No one knows how Kailasa was made.' What's known: scholars largely understand the method - top-down excavation with chisels and hammers, planned carefully over years; the wonder is human skill, not mystery tech."),
 ("Konark Sun Temple, Odisha", "सच या मिथक? 'A giant magnet on top made the idol float and pulled ships.' What's known: this is a popular legend with no archaeological evidence; iron beams were used in the structure."),
 ("Ramappa Temple, Telangana", "सच या मिथक? 'Its bricks float on water.' What's known: the shikhara was built with very light, porous bricks, which is documented; claims of floating are widely repeated but test reports are not from an authoritative source - say so."),
 ("Krishna's Butter Ball, Mamallapuram", "सच या मिथक? 'A boulder that defies gravity.' What's known: it is a natural granite boulder resting on a slope with a wide enough contact base; the attempts to move it are told as stories."),
 ("Shivalinga 'radiation' claim", "सच या मिथक? 'Shivalingas emit radiation like nuclear reactors.' What's known: no scientific evidence; respectful - faith in Shiva does not need this claim."),
 ("Kedarnath to Rameswaram '79° line'", "सच या मिथक? 'Seven Shiva temples from Kedarnath to Rameswaram lie on one exact straight longitude.' What's known: they are roughly between 79°E and 80°E, not on an exact line."),
 ("Vittala Temple, Hampi", "सच या मिथक? 'The British cut a musical pillar open to find the secret.' What's known: no record of this; the sound comes from the pillars' shape and dense stone, which studies of resonance support."),
 ("Virupaksha Temple, Hampi", "सच या मिथक? 'A mysterious upside-down shadow of the gopuram appears inside.' What's known: it's real - a small opening acts like a pinhole camera; the 'mystery' is simple physics, still beautiful."),
 ("Padmanabhaswamy Temple, Thiruvananthapuram", "सच या मिथक? 'Vault B has a snake door that only a mantra can open.' What's known: vault B has not been opened; the snake-door and mantra story is belief; no evidence either way - respectful."),
 ("Somnath Baan Stambh, Gujarat", "सच या मिथक? 'From Somnath straight south there is no land until Antarctica,' as the arrow pillar says. What's known: on a map that line does pass through open ocean - mostly true, with the nuance of the exact direction."),
 ("Jagannath Temple, Puri", "सच या मिथक? 'Inside the Singhadwara you cannot hear the sea.' What's known: it's a subjective impression - thick walls and crowd noise muffle sound; no measurement shows silence."),
 ("Shani Shingnapur, Maharashtra", "सच या मिथक? 'A village with no doors and no theft ever.' What's known: many homes traditionally had no doors out of faith in Shani; news reports later recorded some thefts; gentle tone."),
 ("Hoysala temples, Belur/Halebidu", "सच या मिथक? 'The shining round pillars were made by machines, so ancient people had modern tech.' What's known: scholars think they were turned on a stone lathe and polished by hand - skill, not machines."),
 ("Nidhivan, Vrindavan", "सच या मिथक? 'Krishna does Raas Leela at night; anyone who watches goes mad.' What's known: this is a devotional belief; the grove is closed at night; no evidence either way; respect the faith."),
 ("Tirumala Venkateswara, Andhra Pradesh", "सच या मिथक? 'The Tirupati laddu has its own GI tag.' What's known: true - it received a Geographical Indication tag (2009), so no one else can sell under that name. A 'सच' reel."),
 ("Meenakshi Amman Temple, Madurai", "सच या मिथक? 'The temple has 33,000 sculptures.' What's known: the number is widely repeated but no official count is published - say 'हज़ारों'."),
 ("Brihadeeswarar Temple, Thanjavur", "सच या मिथक? 'The capstone on top is one 80-ton stone.' What's known: widely claimed; experts say it may be made of more than one piece; no confirmed measurement."),
 ("Temple bells", "सच या मिथक? 'A temple bell's echo lasts exactly 7 seconds and activates 7 chakras.' What's known: no study supports this; bells ring because of alloy and shape; devotion doesn't need the claim."),
 ("Copper plates under idols", "सच या मिथक? 'Copper plates under the idol absorb cosmic energy.' What's known: yantras on copper are a ritual tradition; the 'energy' claim has no scientific proof."),
 ("Pradakshina (circumambulation)", "सच या मिथक? 'We walk clockwise because the earth rotates that way.' What's known: the tradition is to keep the deity on your right (an auspicious side); the earth-rotation link is a modern add-on."),
 ("Nataraja Temple, Chidambaram", "सच या मिथक? 'Chidambaram is at the centre of the earth's magnetic equator.' What's known: the magnetic equator in India passes much further south, near the tip of the peninsula - the claim doesn't hold."),
 ("Kanyakumari, Tamil Nadu", "सच या मिथक? 'At Kanyakumari you can see three seas in three colours.' What's known: it is a meeting point of three waters; differences in colour come from depth, sand and light and are not always visible."),
 ("Seven Pagodas, Mamallapuram", "सच या मिथक? 'Six more temples lie under the sea at Mamallapuram.' What's known: after the 2004 tsunami, the receding sea exposed old structures and the ASI found remains of a temple near the shore; 'six full temples' is unconfirmed."),
 ("Bet Dwarka, Gujarat", "सच या मिथक? 'Krishna's sunken Dwarka has been found.' What's known: marine archaeology off Dwarka found stone structures and anchors; their age and identity are still debated."),
 ("Ganesha 'drinking milk' (1995)", "सच या मिथक? 'In 1995 Ganesha idols drank milk across the world.' What's known: scientists explained it as capillary action and surface tension; devotees' faith respected."),
 ("Ellora Caves", "सच या मिथक? 'Secret tunnels under Ellora lead to an underground city.' What's known: there are small passages and drains, but no evidence of any underground city."),
]

# cliffhanger stories: (temple, start & stop, how it ends)
CLIFFS = [
 ("Padmanabhaswamy Temple, Thiruvananthapuram", "June 2011, a court-appointed team opens the temple's sealed vaults for an inventory… stop as the first chest is opened.", "the inventory revealed gold, jewels and coins of enormous value, making it one of the richest treasures ever recorded in a temple."),
 ("Kedarnath, Uttarakhand", "the night of 16 June 2013 - a flood from Chorabari lake races down towards Kedarnath… stop as a huge rock rolls down with the water.", "the boulder (now called Bhim Shila) lodged behind the temple and the water split around it; the temple stood though the town was devastated; devotees see grace, geologists see chance - both said gently."),
 ("Jagannath Temple, Puri", "14 July 2024 - a sealed treasure room, the Ratna Bhandar, is about to be opened after 46 years… stop at the door.", "officials entered for an inventory and repairs; valuables were shifted to a temporary strong room (no political angle)."),
 ("Banke Bihari Temple, Vrindavan", "Swami Haridas sings to his Lord in the groves of Nidhivan, his disciples beg to see the Lord… stop as a light appears.", "the katha says Radha-Krishna appeared and merged into one form - the Banke Bihari idol."),
 ("Dwarkadhish Temple, Dwarka", "Mirabai, after a life of devotion, reaches Dwarka and enters the temple to sing one last time… stop as the doors close.", "legend says when the doors opened, only her sari was found wrapped around Krishna's idol - she had merged with him (told as legend)."),
 ("Dakshineswar Kali Temple, Kolkata", "young priest Gadadhar, longing to see Kali, grabs the sword hanging in the shrine… stop there.", "he described seeing an ocean of light of the Mother - the experience that began Sri Ramakrishna's spiritual life (as recorded by his disciples)."),
 ("Angkor Wat, Cambodia", "1860, French explorer Henri Mouhot pushes through the Cambodian jungle and sees towers rising from the trees… stop.", "his writings made Angkor famous in Europe; local monks had never left - it was never truly 'lost'."),
 ("Tirumala Venkateswara", "a devotee named Hathiram Bavaji plays dice every night with a visitor who he believes is the Lord… stop when the king hears.", "katha: jailed and given a cart of sugarcane to finish, he was helped overnight by an elephant - the Lord himself (legend)."),
 ("Karni Mata Temple, Deshnok", "Karni Mata's stepson Lakshman drowns in a pond; she goes to Yama to ask for him back… stop at Yama's reply.", "katha: Yama agreed that her clan would be reborn as rats (kabbas) - why rats are revered at Deshnok."),
 ("Srikalahasti Temple", "a hunter, Kannappa, sees blood flowing from the linga's eye… stop as he takes out his arrow.", "katha: he offered his own eye, and was about to give the second when Shiva stopped him - he became Bhakta Kannappa, a Nayanar saint."),
 ("Kothandaramaswamy Temple, Dhanushkodi", "December 1964, a cyclone hits Dhanushkodi at night; a train is approaching the town… stop.", "the cyclone destroyed the town and the train, a tragedy; a small Kothandaramaswamy temple nearby is said to have survived - frame as 'कहा जाता है', compassionate tone."),
 ("Sivapuram Nataraja", "a Chola bronze Nataraja from a Tamil village quietly disappears and appears decades later in a foreign collection… stop.", "after a long legal effort it was returned to India in 1986 - a story of stolen idols coming home."),
 ("Kalady, Kerala (Adi Shankara)", "young Shankara, wanting to become a sannyasi, is bathing in the river when a crocodile grabs his leg… stop.", "katha: he asked his mother for permission to take sannyas as his last wish; she agreed and the crocodile let go."),
 ("Virupaksha, Hampi (founding of Vijayanagara)", "two brothers, Harihara and Bukka, see a hare turn around and chase their hunting dogs… stop.", "legend: sage Vidyaranya said such a brave land must hold a capital - and Vijayanagara was founded there (legend)."),
 ("Pashupatinath, Kathmandu", "25 April 2015 - a huge earthquake shakes Kathmandu, old temples fall around the city… stop at Pashupatinath's gate.", "the main Pashupatinath temple suffered little damage and became a refuge for mourning families; compassionate tone."),
 ("Vaishno Devi", "the young Vaishnavi runs up the hills, Bhairon Nath chasing her… stop at the cave mouth.", "katha: in the cave she took the form of the goddess and Bhairon was slain; she forgave him, so pilgrims also visit Bhairon temple to complete the yatra."),
 ("Sankat Mochan Temple, Varanasi", "Tulsidas meets a spirit who promises to show him the way to Hanuman, who comes to Ram katha disguised… stop.", "katha: Tulsidas recognised the old leper as Hanuman, who blessed him; Sankat Mochan is believed founded at that spot."),
 ("Jagannath Rath Yatra, Puri", "the Rath Yatra chariot suddenly stops on Grand Road and will not move… stop.", "the chariot traditionally pauses near the tomb of Salabega, a devotee poet of Jagannath whose Odia bhajans are still sung - a story of devotion beyond boundaries."),
 ("Bhadrachalam Temple, Telangana", "the tax collector Kancherla Gopanna spends state money to build a Rama temple and is thrown in jail… stop.", "katha: two youths appeared at the ruler's palace and paid the full sum in gold coins - devotees believe they were Rama and Lakshmana; Gopanna became Bhakta Ramadasu."),
 ("Tirumala Venkateswara", "Anantalwar is digging a tank at Tirumala; a boy keeps disturbing him, and in anger he throws his crowbar… stop.", "katha: it struck the boy's chin, and later blood was seen on the deity's chin - which is why camphor/sandal paste is applied there to this day."),
 ("Nataraja at CERN, Geneva", "at the world's biggest physics lab, where scientists smash particles, a 2-metre statue stands at the entrance… stop: whose statue?", "a Nataraja, gifted by India in 2004, chosen as a metaphor for the cosmic dance of particles."),
 ("Kanyakumari (Vivekananda Rock)", "December 1892, a young monk with no money for a boat jumps into the sea at Kanyakumari… stop.", "Swami Vivekananda swam to the rock, meditated for three days; the Vivekananda Rock Memorial stands there now."),
 ("Ranganathaswamy, Srirangam", "a girl named Andal insists she will marry only Lord Ranganatha… stop as the wedding procession reaches Srirangam.", "katha: she entered the sanctum and merged into the deity; her Tiruppavai is still sung in Margazhi."),
 ("Jagannath Temple, Puri (Chaitanya)", "Chaitanya Mahaprabhu sees Jagannath for the first time and faints in ecstasy… stop.", "he was carried to the home of scholar Sarvabhauma Bhattacharya and spent his later life in Puri singing kirtan."),
 ("Khatu Shyam Temple, Rajasthan", "before the Mahabharata war, a warrior Barbarika says he can end it with three arrows… stop when Krishna asks for a gift.", "katha: he gave his head; Krishna blessed him to be worshipped as Shyam in Kali Yuga - Khatu Shyam ji."),
 ("Ahobilam, Andhra Pradesh", "Hiranyakashipu strikes a pillar asking 'Is your Vishnu in this too?'… stop.", "katha: Narasimha burst out; at Ahobilam a split rock called Ugra Stambham is believed to be that pillar."),
 ("Nanda Devi Raj Jat, Uttarakhand", "about once in 12 years, a four-horned ram is born in Garhwal and a 280 km walk begins… stop: where does the ram go?", "the ram leads the Nanda Devi Raj Jat yatra to Homkund and walks on alone into the Himalaya carrying offerings to the goddess (documented yatra)."),
 ("Brihadeeswarar Temple, Thanjavur", "1,000 years ago a master builder must lift huge stones to the top of the tallest tower of his time… stop: how?", "his name is recorded in inscriptions (Kunjara Mallan Raja Raja Perunthachan); theories include an earthen ramp - present it as theory."),
 ("Tirumala (Annamacharya)", "1922, workers open a sealed stone room in the Tirumala temple… stop.", "inside were thousands of copper plates carrying the kirtanas of Annamacharya, the 15th-century saint-poet."),
 ("Sakshi Gopal, Odisha", "a young man swears before Gopal's idol that he will keep his promise to marry, then is asked for a witness… stop: who will be witness?", "katha: the idol of Gopal itself walked behind him to testify - Sakshi Gopal temple."),
]

assert len(TEMPLES)==30 and len(FACTS)==30 and len(QUIZ)==30 and len(LEGENDS)==30 and len(RITUALS)==30 and len(MYTHS)==30 and len(CLIFFS)==30


KEYS=['Puri','Jagannath','Thanjavur','Brihadeeswar','Tirumala','Kanyakumari','Hampi','Kedarnath','Ellora','Kailasa','Madurai','Meenakshi','Mamallapuram','Konark','Pashupatinath','Rameswaram','Srirangam','Chidambaram','Padmanabh','Ujjain','Varanasi','Kashi','Dwarka','Vaishno','Srikalahasti','Kanchipuram','Bali','Angkor','Khajuraho','Lepakshi','Udupi','Pandharpur','Sabarimala','Guruvayur','Vrindavan','Karni','Kamakhya','Jwalamukhi','Kalighat','Somnath','Hoysala','Belur','Prambanan','Vittala','Virupaksha','Modhera','Kolkata','Mysuru','Pushkar','Nepal','Sri Lanka','Cambodia','Indonesia']
def kw(s): return {k for k in KEYS if k in s}
used={d:set() for d in range(30)}
for slot,lst in SERIES.items():
    for si,(title,parts) in enumerate(lst):
        for p,(t,_) in enumerate(parts):
            used[si*5+p]|=kw(t)
def assign(lst, getname):
    n=len(lst); res=[None]*n
    def bt(day, remaining):
        if day==n: return True
        # prefer original index order
        for i in sorted(remaining, key=lambda i:(abs(i-day), i)):
            k=kw(getname(lst[i]))
            if k & used[day]: continue
            res[day]=lst[i]; used[day]|=k
            if bt(day+1, remaining-{i}): return True
            used[day]-=k
        return False
    assert bt(0,frozenset(range(n))), "no assignment"
    # recompute used exactly
    return res
TEMPLES=assign(TEMPLES,lambda x:x[0])
MYTHS=assign(MYTHS,lambda x:x[0])
CLIFFS=assign(CLIFFS,lambda x:x[0])
FACTS=assign(FACTS,lambda x:x[0])
LEGENDS=assign(LEGENDS,lambda x:x[0])
RITUALS=assign(RITUALS,lambda x:x[0])
QUIZ=assign(QUIZ,lambda x:x[0])

SLOT_FORMAT = {1:"series",2:"temple",3:"fact",4:"series",5:"quiz",6:"legend",7:"ritual",8:"series",9:"myth_or_fact",10:"cliff"}

items = []
for day in range(1,31):
    di = day-1
    for slot in range(1,11):
        fmt = SLOT_FORMAT[slot]
        o = {"id":f"d{day:02d}-s{slot:02d}","day":day,"slot":slot,"format":fmt,
             "series":"","part":0,"parts":0,"temple_no":0,"temple":"","topic":""}
        if fmt=="series":
            si, part = divmod(di,5)
            title, parts = SERIES[slot][si]
            temple, topic = parts[part]
            o.update(series=title, part=part+1, parts=5, temple=temple,
                     topic=f"भाग {part+1}/5 - {topic}")
        elif fmt=="temple":
            t, topic = TEMPLES[di]
            import re
            o.update(temple_no=day, temple=t, topic=f"मंदिर #{day}: "+re.sub(r"^मंदिर #\d+: ","",topic))
        elif fmt=="fact":
            o.update(temple=FACTS[di][0], topic=FACTS[di][1])
        elif fmt=="quiz":
            t,q,opts,ans = QUIZ[di]
            opener = (f"Opens with yesterday's answer: {QUIZ[di-1][3]}. " if day>1 else "First quiz of the series, explain the rule: answer in comments, revealed tomorrow. ")
            o.update(temple=t, topic=opener+f"Today's question: {q} {opts}. Answer only in pinned_comment: {ans}" + (" (revealed in next month's first quiz)." if day==30 else "."))
        elif fmt=="legend":
            o.update(temple=LEGENDS[di][0], topic=LEGENDS[di][1]+" Told as कथा/मान्यता.")
        elif fmt=="ritual":
            o.update(temple=RITUALS[di][0], topic=RITUALS[di][1])
        elif fmt=="myth_or_fact":
            o.update(temple=MYTHS[di][0], topic=MYTHS[di][1])
        elif fmt=="cliff":
            t, start, _ = CLIFFS[di]
            fin = (f"First sentence finishes yesterday's story ({CLIFFS[di-1][0]}): {CLIFFS[di-1][2]} Then new cliffhanger: " if day>1 else "New cliffhanger: ")
            o.update(temple=t, topic=fin+start+(" Follow line promises the ending tomorrow." if day<30 else " Month finale: follow line promises the ending in the first reel of next month's slot 10."))
        items.append(o)

with open(OUT,"w",encoding="utf-8") as f:
    json.dump(items,f,ensure_ascii=False,indent=1)
print("wrote",len(items))
