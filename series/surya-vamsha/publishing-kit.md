# YouTube upload kit: सूर्यवंश कथा

Everything to type into YouTube: the channel set-up, the settings for every upload, the playlists,
and for episodes 1 to 46 (the rest of the 84 come later) the title, description (with chapters once the episode is made),
tags, pinned comment and thumbnail words. Made by `make_publish_kit.py` from the scripts, so every
description quotes that episode's own opening lines and sources.

For every finished episode there is also a ready folder in `youtube-upload/EpNN/`: the thumbnail,
the Hindi subtitle file, and `upload.txt` with all the text below for that episode.

## 1. Channel name

**सूर्यवंश कथा | Suryavansh Katha**, handle **@SuryavanshKatha**. If the handle is taken, use `@SuryavanshKathaHindi`.

Why: it says exactly what the channel is (the story of the Sun dynasty, from Manu to Lav and Kush),
people search the word in both Hindi and English, and the tagline **"हर कथा, स्रोत के साथ।"** (Every story, with its source.)
is what sets it apart: every episode shows its source on screen.

## 2. Channel set-up (YouTube Studio → Customisation)

| field | what to enter |
| --- | --- |
| Name (max 50) | `सूर्यवंश कथा | Suryavansh Katha` |
| Handle | `@SuryavanshKatha` |
| Picture | `youtube/profile-picture-800x800.png` (channel pictures zip) |
| Banner | `youtube/banner-2560x1440.jpg` |
| Video watermark | `youtube/watermark-150x150.png`, display: entire video |
| Channel trailer | Episode 1 (the fish and the flood) |
| Featured section | playlist "सूर्यवंश कथा: संपूर्ण शृंखला" |
| Country | India |
| Banner text | **सूर्यवंश कथा** · हर कथा, स्रोत के साथ। · नए एपिसोड हर मंगलवार और शुक्रवार (change the days in the banner if you post on other days) |

**Description (Customisation → Basic info):**
```
मनु की नाव को खींचती एक सुनहरी मछली से लेकर… श्रीराम के पुत्र लव और कुश तक।
यह है सूर्यवंश की पूरी कथा: वह वंश जिसमें इक्ष्वाकु, मान्धाता, हरिश्चंद्र, सगर, भगीरथ, रघु, दशरथ और श्रीराम हुए।

84 एपिसोड, लगभग 7 से 9 मिनट के, ठीक क्रम में।
आधार: श्रीमद्भागवत महापुराण, स्कंध 9 (अध्याय 6 से 12), साथ में वाल्मीकि रामायण, कालिदास का रघुवंशम् और तुलसीदास का रामचरितमानस।

हर कथा, स्रोत के साथ।
हर एपिसोड में स्क्रीन पर लिखा होता है कि कथा किस ग्रंथ से है। जहाँ कथा लोक-परंपरा की है, वहाँ भी साफ़ बताया जाता है।

नए एपिसोड: हर मंगलवार और शुक्रवार।
शुरुआत यहाँ से करें: एपिसोड 1, "इक्ष्वाकु से पहले: वह मछली जिसने सूर्यवंश को बचाया"।

The story of the Sun dynasty (Suryavansh), from Manu to Lav and Kush, in Hindi.
84 episodes based on the Bhagavata Purana (Book 9), with the source shown on screen in every episode.
Narration: AI voice (ElevenLabs). Illustrations: AI-generated (Google).
```

**Channel keywords (Settings → Channel → Basic info):**
```
सूर्यवंश, सूर्यवंश कथा, Suryavansh, Suryavanshi, भागवत पुराण, श्रीमद्भागवत, Bhagavata Purana, Srimad Bhagavatam, रामायण, Ramayan, श्रीराम, इक्ष्वाकु, रघुवंश, राजा हरिश्चंद्र, भगीरथ, गंगावतरण, पौराणिक कथा, हिंदू पौराणिक कथा, Indian mythology, Hindu mythology, Hindi kahani, धार्मिक कथा
```

## 3. Upload defaults (Settings → Upload defaults, set once)

| field | value |
| --- | --- |
| Category | Education |
| Video language | Hindi |
| Title and description language | Hindi |
| Caption certification | None of these / not aired on TV |
| Licence | Standard YouTube licence |
| Comments | On, hold potentially inappropriate comments for review |
| Shorts remixing | Allow |

## 4. For every upload

1. **Video:** the episode's MP4 (1920×1080, 25 fps).
2. **Title, description, tags:** copy from the episode's section below (or its `upload.txt`).
3. **Thumbnail:** `epNN-thumbnail-1280x720.jpg`.
4. **Playlists:** the king's playlist and "सूर्यवंश कथा: संपूर्ण शृंखला".
5. **Audience:** **No, it's not made for kids** (made-for-kids turns off comments and the mini-player).
6. **Altered or synthetic content:** **No** for these painted illustrations (they don't show realistic people or events). The AI voice and AI pictures are disclosed in every description anyway.
7. **Subtitles:** Subtitles → Add language Hindi → Upload file → *With timing* → `epNN.srt`.
8. **Chapters:** already in the description (the timestamps make YouTube chapters automatically).
9. **End screen:** "Video: best for viewer" + "Playlist: सूर्यवंश कथा: संपूर्ण शृंखला" + Subscribe, from the last 15 s.
10. **Cards:** at the end of each episode, a card to the next episode once it's published.
11. **Pinned comment:** post the episode's pinned comment from your channel and pin it.
12. **Visibility:** Schedule (two episodes a week works well), so new episodes go out at the same time.

**YouTube Shorts (optional):** cut a 30-60 s vertical clip from each episode's hook, upload it as a
Short with the text in the episode's "YouTube Short" box, and set **Related video** to the full
episode. Shorts bring new viewers to the long episodes.

**Hashtags:** each description carries at most 15 (YouTube ignores all of them above 60, and shows
the first three above the title).

## 5. Playlists (create these once; add each episode to its king's playlist and to the full series)

| playlist | title | description |
| --- | --- | --- |
| all | सूर्यवंश कथा: संपूर्ण शृंखला (84 एपिसोड) | मनु से लव-कुश तक, सूर्यवंश की पूरी कथा क्रम से। श्रीमद्भागवत स्कंध 9 पर आधारित, हर कथा के स्रोत स्क्रीन पर। |
| arc 1 | इक्ष्वाकु: सूर्यवंश कथा भाग 1 (6 एपिसोड) | इक्ष्वाकु की पूरी कथा, 6 एपिसोड में, एपिसोड 1 से 6 तक। स्रोत: SB 9.1 आदि, हर एपिसोड में स्क्रीन पर। |
| arc 2 | मान्धाता: सूर्यवंश कथा भाग 2 (7 एपिसोड) | मान्धाता की पूरी कथा, 7 एपिसोड में, एपिसोड 7 से 13 तक। स्रोत: SB 9.6 आदि, हर एपिसोड में स्क्रीन पर। |
| arc 3 | त्रिशंकु: सूर्यवंश कथा भाग 3 (6 एपिसोड) | त्रिशंकु की पूरी कथा, 6 एपिसोड में, एपिसोड 14 से 19 तक। स्रोत: SB 9.7 आदि, हर एपिसोड में स्क्रीन पर। |
| arc 4 | राजा हरिश्चंद्र: सूर्यवंश कथा भाग 4 (7 एपिसोड) | राजा हरिश्चंद्र की पूरी कथा, 7 एपिसोड में, एपिसोड 20 से 26 तक। स्रोत: SB 9.7 आदि, हर एपिसोड में स्क्रीन पर। |
| arc 5 | राजा सगर: सूर्यवंश कथा भाग 5 (7 एपिसोड) | राजा सगर की पूरी कथा, 7 एपिसोड में, एपिसोड 27 से 33 तक। स्रोत: SB 9.8 आदि, हर एपिसोड में स्क्रीन पर। |
| arc 6 | भगीरथ: सूर्यवंश कथा भाग 6 (8 एपिसोड) | भगीरथ की पूरी कथा, 8 एपिसोड में, एपिसोड 34 से 41 तक। स्रोत: SB 9.9 आदि, हर एपिसोड में स्क्रीन पर। |
| arc 7 | राजा रघु: सूर्यवंश कथा भाग 7 (5 एपिसोड) | राजा रघु की पूरी कथा, 5 एपिसोड में, एपिसोड 42 से 46 तक। स्रोत: SB 9.10 आदि, हर एपिसोड में स्क्रीन पर। |

## 6. Every episode

Each episode below has everything for its YouTube upload. Copy each box as it is. Where the description says `[link]`, paste that episode's YouTube link once it is up. Chapters are filled in for episodes whose narration is already rendered; for the others, run `python3 make_publish_kit.py` again after rendering.

### E01 · इक्ष्वाकु से पहले: वह मछली जिसने सूर्यवंश को बचाया

*The Sun's Family: Before Ikshvaku Was Born* · इक्ष्वाकु, भाग 1/6 · थंबनेल पर: **मनु की मछली** (English: MANU'S FISH)

**YouTube title** (65/100)
```
इक्ष्वाकु से पहले: वह मछली जिसने सूर्यवंश को बचाया | सूर्यवंश कथा
```
**YouTube description**
```
एक समय था… जब पूरी पृथ्वी जल में डूब गई थी।
न पर्वत बचे… न नगर… न राजा।
बची थी… एक नाव। और उस नाव को खींच रही थी… एक मछली।
सोचिए… जिस वंश में श्रीराम जन्मे… उस वंश का बीज… एक मछली की कृपा से बचा था।

सूर्यवंश कथा · एपिसोड 1 / 84 · इक्ष्वाकु (भाग 1 / 6)
In this episode: Who the Sun dynasty descends from: Vivasvan, Vaivasvata Manu, and the fish that saved Manu.

📜 स्रोत: श्रीमद्भागवत 8.24 (मत्स्य अवतार) · 9.1 (मनु, इला, सुद्युम्न) · 9.2 · 9.6
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:22 कथा का द्वार
0:46 पहला दृश्य: चोरी हुए वेद
1:39 दूसरा दृश्य: अंजलि में मछली
2:50 तीसरा दृश्य: सात दिन
4:23 चौथा दृश्य: सत्यव्रत बने मनु
4:41 पाँचवाँ दृश्य: इला, जो सुद्युम्न बनी
6:47 समाधान: इक्ष्वाकु का आगमन
7:07 समापन

▶ अगला एपिसोड: E02 इक्ष्वाकु: छींक से जन्मा राजा, जिससे इक्ष्वाकु वंश चला
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #इक्ष्वाकु #भागवतपुराण #Ikshvaku #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (289/500)
```
इक्ष्वाकु से पहले: वह मछली जिसने सूर्यवंश को बचाया, The Sun's Family: Before Ikshvaku Was Born, इक्ष्वाकु, Ikshvaku, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E02 इक्ष्वाकु: छींक से जन्मा राजा, जिससे इक्ष्वाकु वंश चला
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
एक समय था… जब पूरी पृथ्वी जल में डूब गई थी। 🔱 इक्ष्वाकु से पहले: वह मछली जिसने सूर्यवंश को बचाया
पूरी कथा: सूर्यवंश कथा · एपिसोड 1 (Related video में लिंक)
#Shorts #सूर्यवंश #इक्ष्वाकु #पौराणिककथा
```

### E02 · इक्ष्वाकु: छींक से जन्मा राजा, जिससे इक्ष्वाकु वंश चला

*Ikshvaku: The King Born From a Sneeze* · इक्ष्वाकु, भाग 2/6 · थंबनेल पर: **एक खरगोश। देश निकाला।** (English: 1 RABBIT. EXILED.)

**YouTube title** (69/100)
```
इक्ष्वाकु: छींक से जन्मा राजा, जिससे इक्ष्वाकु वंश चला | सूर्यवंश कथा
```
**YouTube description**
```
अयोध्या का नाम आपने सुना है। … लेकिन बहुत कम लोग जानते हैं कि अयोध्या के पहले राजा ने अपने ही ज्येष्ठ पुत्र को राज्य से क्यों निकाल दिया था।
कारण था… एक खरगोश।
और जिस पुत्र को निकाला गया… उसी के वंश से श्रीराम को उनका एक नाम मिला।

सूर्यवंश कथा · एपिसोड 2 / 84 · इक्ष्वाकु (भाग 2 / 6)
In this episode: Ikshvaku's birth, his hundred sons, and the rabbit that got his eldest son exiled.

📜 स्रोत: श्रीमद्भागवत महापुराण, नवम स्कंध, अध्याय 6 (श्रीमद्भा. 9.6)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:21 कथा का द्वार
1:01 पहला दृश्य: सूर्य से मनु तक
1:44 दूसरा दृश्य: छींक से जन्म
2:27 तीसरा दृश्य: सौ पुत्र और एक नक्शा
3:28 चौथा दृश्य: खरगोश
4:55 पाँचवाँ दृश्य: दंड
6:17 छठा दृश्य: राजा ने सब त्याग दिया
6:56 सातवाँ दृश्य: शशाद लौटता है
7:31 समाधान: श्रीराम "काकुत्स्थ" क्यों कहलाए
8:14 समापन

▶ अगला एपिसोड: E03 निमि: इक्ष्वाकु का वह पुत्र जो हर पलक में है
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #इक्ष्वाकु #भागवतपुराण #Ikshvaku #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (288/500)
```
इक्ष्वाकु: छींक से जन्मा राजा, जिससे इक्ष्वाकु वंश चला, Ikshvaku: The King Born From a Sneeze, इक्ष्वाकु, Ikshvaku, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E03 निमि: इक्ष्वाकु का वह पुत्र जो हर पलक में है
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
अयोध्या का नाम आपने सुना है। … लेकिन बहुत कम लोग जानते हैं कि अयोध्या के पहले राजा ने अपने ही ज्येष्ठ पुत्र को राज्य से क्यों निकाल दिया था। 🔱 इक्ष्वाकु: छींक से जन्मा राजा, जिससे इक्ष्वाकु वंश चला
पूरी कथा: सूर्यवंश कथा · एपिसोड 2 (Related video में लिंक)
#Shorts #सूर्यवंश #इक्ष्वाकु #पौराणिककथा
```

### E03 · निमि: इक्ष्वाकु का वह पुत्र जो हर पलक में है

*Nimi: Ikshvaku's Son Who Lives in Every Blink* · इक्ष्वाकु, भाग 3/6 · थंबनेल पर: **देह नहीं बची** (English: NO BODY LEFT)

**YouTube title** (59/100)
```
निमि: इक्ष्वाकु का वह पुत्र जो हर पलक में है | सूर्यवंश कथा
```
**YouTube description**
```
अभी… आपने पलक झपकाई।
भागवत कहता है… उस पल में एक राजा रहता है। एक राजा, जिसने अपनी देह लौटाने से मना कर दिया था। उसका नाम था… निमि।

सूर्यवंश कथा · एपिसोड 3 / 84 · इक्ष्वाकु (भाग 3 / 6)
In this episode: Ikshvaku's son Nimi, the curse he and Vasishtha traded, and the line that leads to Sita's father Janaka.

📜 स्रोत: श्रीमद्भागवत 9.13 (निमि और मिथिला का वंश)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:16 कथा का द्वार
0:38 पहला दृश्य: एक यज्ञ, दो निमंत्रण
1:30 दूसरा दृश्य: शाप के बदले शाप
2:18 तीसरा दृश्य: "मुझे देह नहीं चाहिए"
4:01 चौथा दृश्य: बिना माँ के जन्मा राजा
4:57 पाँचवाँ दृश्य: राजा भी, योगी भी
6:02 समाधान: सीता तक
6:39 समापन

▶ अगला एपिसोड: E04 ककुत्स्थ: वह राजकुमार जो इंद्र पर सवार हुआ
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #इक्ष्वाकु #भागवतपुराण #Ikshvaku #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (286/500)
```
निमि: इक्ष्वाकु का वह पुत्र जो हर पलक में है, Nimi: Ikshvaku's Son Who Lives in Every Blink, इक्ष्वाकु, Ikshvaku, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E04 ककुत्स्थ: वह राजकुमार जो इंद्र पर सवार हुआ
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
अभी… आपने पलक झपकाई। 🔱 निमि: इक्ष्वाकु का वह पुत्र जो हर पलक में है
पूरी कथा: सूर्यवंश कथा · एपिसोड 3 (Related video में लिंक)
#Shorts #सूर्यवंश #इक्ष्वाकु #पौराणिककथा
```

### E04 · ककुत्स्थ: वह राजकुमार जो इंद्र पर सवार हुआ

*Kakutstha: The Prince Who Rode Indra Into Battle* · इक्ष्वाकु, भाग 4/6 · थंबनेल पर: **देवता पर सवार** (English: RIDING A GOD)

**YouTube title** (57/100)
```
ककुत्स्थ: वह राजकुमार जो इंद्र पर सवार हुआ | सूर्यवंश कथा
```
**YouTube description**
```
देवताओं का राजा… इंद्र। … और एक दिन इंद्र को एक मनुष्य राजा की सवारी बनना पड़ा।
और उस दिन जो नाम पड़ा… उसी से बना नाम हज़ारों वर्ष बाद श्रीराम को पुकारने के लिए इस्तेमाल हुआ।

सूर्यवंश कथा · एपिसोड 4 / 84 · इक्ष्वाकु (भाग 4 / 6)
In this episode: Puranjaya rides Indra in bull form against the asuras, and why Rama is called Kakutstha.

📜 स्रोत: श्रीमद्भागवत 9.6 · संदर्भ: 9.9 (खट्वांग), 10.51 (मुचुकुंद), वाल्मीकि रामायण (दशरथ)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:16 कथा का द्वार
0:35 पहला दृश्य: देवता हार रहे थे
1:13 बीच का दृश्य: देवताओं को मनुष्य क्यों चाहिए?
2:09 दूसरा दृश्य: शर्त
2:44 तीसरा दृश्य: ककुद पर बैठा योद्धा
3:30 चौथा दृश्य: तीन नाम
4:10 पाँचवाँ दृश्य: एक पैटर्न
5:08 छठा दृश्य: इंद्र का अहंकार
6:07 समाधान: आगे का वंश
6:20 समापन

▶ अगला एपिसोड: E05 धुंधुमार: एक दैत्य के विरुद्ध 21,000 पुत्र
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #इक्ष्वाकु #भागवतपुराण #Ikshvaku #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (287/500)
```
ककुत्स्थ: वह राजकुमार जो इंद्र पर सवार हुआ, Kakutstha: The Prince Who Rode Indra Into Battle, इक्ष्वाकु, Ikshvaku, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E05 धुंधुमार: एक दैत्य के विरुद्ध 21,000 पुत्र
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
देवताओं का राजा… इंद्र। … और एक दिन इंद्र को एक मनुष्य राजा की सवारी बनना पड़ा। 🔱 ककुत्स्थ: वह राजकुमार जो इंद्र पर सवार हुआ
पूरी कथा: सूर्यवंश कथा · एपिसोड 4 (Related video में लिंक)
#Shorts #सूर्यवंश #इक्ष्वाकु #पौराणिककथा
```

### E05 · धुंधुमार: एक दैत्य के विरुद्ध 21,000 पुत्र

*Dhundhumara: 21,000 Sons Against 1 Demon* · इक्ष्वाकु, भाग 5/6 · थंबनेल पर: **केवल 3 लौटे** (English: ONLY 3 CAME BACK)

**YouTube title** (57/100)
```
धुंधुमार: एक दैत्य के विरुद्ध 21,000 पुत्र | सूर्यवंश कथा
```
**YouTube description**
```
रेत के नीचे… कोई सो रहा था।
और जब वह साँस लेता… तो धरती काँप उठती। आकाश धुएँ से भर जाता।
एक राजा अपने इक्कीस हज़ार पुत्रों को लेकर उसे जगाने गया।
और लौटे… केवल तीन।

सूर्यवंश कथा · एपिसोड 5 / 84 · इक्ष्वाकु (भाग 5 / 6)
In this episode: Kuvalayashva and the demon Dhundhu under the sand, and the three sons who survived.

📜 स्रोत: श्रीमद्भागवत 9.6 (मूल घटना) · महाभारत, वन पर्व (विस्तृत कथा)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:19 कथा का द्वार
0:45 पहला दृश्य: भागवत क्या कहता है
1:26 दूसरा दृश्य: रेत का सागर
2:15 बीच का दृश्य: मधु और कैटभ कौन थे?
3:33 तीसरा दृश्य: बूढ़ा राजा, युवा पुत्र
4:21 चौथा दृश्य: सात दिन की खुदाई
5:07 पाँचवाँ दृश्य: आग पर जल
5:52 अंतिम दृश्य: धुंधुमार नाम का अर्थ
6:35 समाधान: तीन पुत्र
7:07 समापन

▶ अगला एपिसोड: E06 श्रावस्ती: वह नगर जो एक सूर्यवंशी राजा ने बसाया
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #इक्ष्वाकु #भागवतपुराण #Ikshvaku #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (279/500)
```
धुंधुमार: एक दैत्य के विरुद्ध 21,000 पुत्र, Dhundhumara: 21,000 Sons Against 1 Demon, इक्ष्वाकु, Ikshvaku, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E06 श्रावस्ती: वह नगर जो एक सूर्यवंशी राजा ने बसाया
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
रेत के नीचे… कोई सो रहा था। 🔱 धुंधुमार: एक दैत्य के विरुद्ध 21,000 पुत्र
पूरी कथा: सूर्यवंश कथा · एपिसोड 5 (Related video में लिंक)
#Shorts #सूर्यवंश #इक्ष्वाकु #पौराणिककथा
```

### E06 · श्रावस्ती: वह नगर जो एक सूर्यवंशी राजा ने बसाया

*Shravasti: The City a Sun King Founded* · इक्ष्वाकु, भाग 6/6 · थंबनेल पर: **आज भी खड़ा है** (English: STILL STANDING)

**YouTube title** (62/100)
```
श्रावस्ती: वह नगर जो एक सूर्यवंशी राजा ने बसाया | सूर्यवंश कथा
```
**YouTube description**
```
उत्तर प्रदेश में… कुछ पुरानी ईंटें हैं।
लोग उन्हें देखने दुनिया भर से आते हैं। श्रीलंका से, थाईलैंड से, जापान से।
पर बहुत कम लोग जानते हैं… भागवत के अनुसार इस नगर को बसाया था… श्रीराम के एक पूर्वज ने।
और इसी नगर का राजा बना… श्रीराम का पुत्र लव।

सूर्यवंश कथा · एपिसोड 6 / 84 · इक्ष्वाकु (भाग 6 / 6)
In this episode: The city King Shravasta founded, later Lava's capital and the Buddha's Jetavana, still standing as ruins.

📜 स्रोत: श्रीमद्भागवत 9.6 (शावस्त और श्रावस्ती) · वाल्मीकि रामायण, उत्तर कांड (लव और श्रावस्ती) · बौद्ध और जैन परंपरा · पुरातत्व
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:24 कथा का द्वार
0:43 पहला दृश्य: शावस्त
1:23 दूसरा दृश्य: लव का राज्य
2:10 तीसरा दृश्य: सोने से ढकी भूमि
3:15 चौथा दृश्य: बुद्ध की नगरी
4:05 बीच का दृश्य: दो नगर, एक राज्य
4:59 पाँचवाँ दृश्य: जैन परंपरा
5:29 छठा दृश्य: आज के खंडहर
6:12 समाधान
6:30 समापन

▶ अगला एपिसोड: E07 मांधाता: पिता से जन्मे, इंद्र ने पाला
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #इक्ष्वाकु #भागवतपुराण #Ikshvaku #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (282/500)
```
श्रावस्ती: वह नगर जो एक सूर्यवंशी राजा ने बसाया, Shravasti: The City a Sun King Founded, इक्ष्वाकु, Ikshvaku, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E07 मांधाता: पिता से जन्मे, इंद्र ने पाला
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
उत्तर प्रदेश में… कुछ पुरानी ईंटें हैं। 🔱 श्रावस्ती: वह नगर जो एक सूर्यवंशी राजा ने बसाया
पूरी कथा: सूर्यवंश कथा · एपिसोड 6 (Related video में लिंक)
#Shorts #सूर्यवंश #इक्ष्वाकु #पौराणिककथा
```

### E07 · मांधाता: पिता से जन्मे, इंद्र ने पाला

*Mandhata: Born From His Father, Fed by Indra* · मान्धाता, भाग 1/7 · थंबनेल पर: **उन्होंने पी लिया** (English: HE DRANK IT)

**YouTube title** (52/100)
```
मांधाता: पिता से जन्मे, इंद्र ने पाला | सूर्यवंश कथा
```
**YouTube description**
```
एक रात… एक राजा को प्यास लगी।
उसने एक कलश का जल पी लिया। वह जल… उसकी रानी के लिए अभिमंत्रित था।
और कुछ महीनों बाद… उस राजा ने स्वयं… एक पुत्र को जन्म दिया।
यह कोई लोककथा नहीं है। यह भागवत का नवम स्कंध है।

सूर्यवंश कथा · एपिसोड 7 / 84 · मान्धाता (भाग 1 / 7)
In this episode: How a childless king drank the consecrated water and gave birth himself.

📜 स्रोत: श्रीमद्भागवत 9.6
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:22 कथा का द्वार
0:43 पहला दृश्य: निःसंतान राजा
1:33 दूसरा दृश्य: ऋषियों का यज्ञ
2:03 तीसरा दृश्य: प्यास
3:04 चौथा दृश्य: जन्म
3:53 पाँचवाँ दृश्य: "मां धाता"
4:48 छठा दृश्य: दो ग्रंथ, एक कथा
6:02 समाधान: बालक, जिससे दस्यु डरते थे
6:30 समापन

▶ अगला एपिसोड: E08 मांधाता के दो नाम: वह सम्राट जिससे दस्यु डरते थे
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #मान्धाता #भागवतपुराण #Mandhata #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (277/500)
```
मांधाता: पिता से जन्मे, इंद्र ने पाला, Mandhata: Born From His Father, Fed by Indra, मान्धाता, Mandhata, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E08 मांधाता के दो नाम: वह सम्राट जिससे दस्यु डरते थे
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
एक रात… एक राजा को प्यास लगी। 🔱 मांधाता: पिता से जन्मे, इंद्र ने पाला
पूरी कथा: सूर्यवंश कथा · एपिसोड 7 (Related video में लिंक)
#Shorts #सूर्यवंश #मान्धाता #पौराणिककथा
```

### E08 · मांधाता के दो नाम: वह सम्राट जिससे दस्यु डरते थे

*Mandhata's 2 Names: The King Thieves Feared* · मान्धाता, भाग 2/7 · थंबनेल पर: **मां धाता** (English: MAM DHATA)

**YouTube title** (63/100)
```
मांधाता के दो नाम: वह सम्राट जिससे दस्यु डरते थे | सूर्यवंश कथा
```
**YouTube description**
```
भागवत में एक पंक्ति है।
"जहाँ से सूर्य उगता है… और जहाँ वह अस्त होता है… वह सारी भूमि मांधाता की कहलाती है।"
इतना बड़ा सम्राट। इतना अजेय।
और फिर भी… एक दिन… एक ही त्रिशूल के सामने… वह राख हो गया।

सूर्यवंश कथा · एपिसोड 8 / 84 · मान्धाता (भाग 2 / 7)
In this episode: What 'Mandhata' and 'Trasaddasyu' mean, and the empire from sunrise to sunset.

📜 स्रोत: श्रीमद्भागवत 9.6 (साम्राज्य, यज्ञ, विवाह) · वाल्मीकि रामायण, उत्तर कांड (मांधाता और लवणासुर)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:21 कथा का द्वार
0:42 पहला दृश्य: दो नाम
1:29 दूसरा दृश्य: सात द्वीपों का सम्राट
2:26 तीसरा दृश्य: बिंदुमती
3:03 चौथा दृश्य: इंद्र का प्रश्न
3:54 पाँचवाँ दृश्य: एक त्रिशूल
4:30 छठा दृश्य: राजधर्म का प्रश्न
5:39 सातवाँ दृश्य: नर्मदा का द्वीप "मांधाता"
6:31 समाधान: कथा क्यों सुनाई गई?
6:55 समापन

▶ अगला एपिसोड: E09 सौभरि: वह ऋषि जिसे एक मछली से ईर्ष्या हुई
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #मान्धाता #भागवतपुराण #Mandhata #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (287/500)
```
मांधाता के दो नाम: वह सम्राट जिससे दस्यु डरते थे, Mandhata's 2 Names: The King Thieves Feared, मान्धाता, Mandhata, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E09 सौभरि: वह ऋषि जिसे एक मछली से ईर्ष्या हुई
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
भागवत में एक पंक्ति है। 🔱 मांधाता के दो नाम: वह सम्राट जिससे दस्यु डरते थे
पूरी कथा: सूर्यवंश कथा · एपिसोड 8 (Related video में लिंक)
#Shorts #सूर्यवंश #मान्धाता #पौराणिककथा
```

### E09 · सौभरि: वह ऋषि जिसे एक मछली से ईर्ष्या हुई

*Saubhari: The Sage Who Envied a Fish* · मान्धाता, भाग 3/7 · थंबनेल पर: **परिवार चाहिए** (English: HE WANTED A FAMILY)

**YouTube title** (56/100)
```
सौभरि: वह ऋषि जिसे एक मछली से ईर्ष्या हुई | सूर्यवंश कथा
```
**YouTube description**
```
एक ऋषि… यमुना के जल के भीतर तप कर रहे थे।
न भूख। न प्यास। न संसार।
और एक दिन… उनकी आँख खुली। सामने एक मछली थी… अपने परिवार के साथ।
और उस एक दृश्य ने… वर्षों का तप हिला दिया।

सूर्यवंश कथा · एपिसोड 9 / 84 · मान्धाता (भाग 3 / 7)
In this episode: Why a sage meditating under the Yamuna decided to marry.

📜 स्रोत: श्रीमद्भागवत 9.6 (सौभरि का तप और इच्छा) · 10.17 (सौभरि और गरुड़) · ऋग्वेद, अष्टम मंडल (सोभरि काण्व)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:20 कथा का द्वार
0:46 पहला दृश्य: वेद का ऋषि
1:12 दूसरा दृश्य: जल के भीतर तप
1:47 तीसरा दृश्य: मछली का परिवार
2:38 चौथा दृश्य: गरुड़ को शाप
3:44 पाँचवाँ दृश्य: जल से बाहर
4:29 छठा दृश्य: इस शृंखला की दूसरी मछली
5:39 सातवाँ दृश्य: जल में तप क्यों?
6:28 समाधान
6:38 समापन

▶ अगला एपिसोड: E10 सौभरि और मांधाता की 50 पुत्रियाँ
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #मान्धाता #भागवतपुराण #Mandhata #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (273/500)
```
सौभरि: वह ऋषि जिसे एक मछली से ईर्ष्या हुई, Saubhari: The Sage Who Envied a Fish, मान्धाता, Mandhata, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E10 सौभरि और मांधाता की 50 पुत्रियाँ
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
एक ऋषि… यमुना के जल के भीतर तप कर रहे थे। 🔱 सौभरि: वह ऋषि जिसे एक मछली से ईर्ष्या हुई
पूरी कथा: सूर्यवंश कथा · एपिसोड 9 (Related video में लिंक)
#Shorts #सूर्यवंश #मान्धाता #पौराणिककथा
```

### E10 · सौभरि और मांधाता की 50 पुत्रियाँ

*Saubhari and Mandhata's 50 Daughters* · मान्धाता, भाग 4/7 · थंबनेल पर: **हर एक ने उन्हें चुना** (English: EVERY ONE CHOSE HIM)

**YouTube title** (47/100)
```
सौभरि और मांधाता की 50 पुत्रियाँ | सूर्यवंश कथा
```
**YouTube description**
```
पचास राजकुमारियाँ।
एक-एक करके… सबने एक ही व्यक्ति को चुना।
और कुछ ही क्षण पहले… वही व्यक्ति… एक बूढ़ा, काँपता हुआ ऋषि था।

सूर्यवंश कथा · एपिसोड 10 / 84 · मान्धाता (भाग 4 / 7)
In this episode: The old sage's request, his transformation, and the palaces he built.

📜 स्रोत: श्रीमद्भागवत 9.6
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:14 कथा का द्वार
0:33 पहला दृश्य: एक माँग
1:23 दूसरा दृश्य: विनम्र रास्ता
2:07 तीसरा दृश्य: रूप का परिवर्तन
2:47 चौथा दृश्य: पचास ने चुना
3:28 पाँचवाँ दृश्य: सम्राट का अहंकार टूटा
4:34 छठा दृश्य: वेद में पचास वधुएँ
5:45 सातवाँ दृश्य: स्वयंवर की परंपरा
6:35 समाधान: क्या यही सुख था?
7:04 समापन

▶ अगला एपिसोड: E11 सौभरि का पश्चाताप: जिसने इसे अपना पतन कहा
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #मान्धाता #भागवतपुराण #Mandhata #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (264/500)
```
सौभरि और मांधाता की 50 पुत्रियाँ, Saubhari and Mandhata's 50 Daughters, मान्धाता, Mandhata, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E11 सौभरि का पश्चाताप: जिसने इसे अपना पतन कहा
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
पचास राजकुमारियाँ। 🔱 सौभरि और मांधाता की 50 पुत्रियाँ
पूरी कथा: सूर्यवंश कथा · एपिसोड 10 (Related video में लिंक)
#Shorts #सूर्यवंश #मान्धाता #पौराणिककथा
```

### E11 · सौभरि का पश्चाताप: जिसने इसे अपना पतन कहा

*Saubhari's Regret: The Sage Who Called It His Fall* · मान्धाता, भाग 5/7 · थंबनेल पर: **अब मुझे देखो** (English: LOOK AT ME NOW)

**YouTube title** (56/100)
```
सौभरि का पश्चाताप: जिसने इसे अपना पतन कहा | सूर्यवंश कथा
```
**YouTube description**
```
उसके पास पचास पत्नियाँ थीं। महल थे। संतानें थीं।
और एक रात… उसने कहा…
"मेरा पतन देखो।"

सूर्यवंश कथा · एपिसोड 11 / 84 · मान्धाता (भाग 5 / 7)
In this episode: Saubhari's own words on desire, and what he did next.

📜 स्रोत: श्रीमद्भागवत 9.6 (अंतिम भाग)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:11 कथा का द्वार
0:35 पहला दृश्य: सुख, और सुख, और सुख
1:17 दूसरा दृश्य: एक रात का प्रश्न
1:47 तीसरा दृश्य: सौभरि के शब्द
2:39 चौथा दृश्य: एक से अनेक
3:19 पाँचवाँ दृश्य: वन की ओर, साथ में
4:02 छठा दृश्य: ययाति ने भी यही कहा
5:09 सातवाँ दृश्य: पचास राजकुमारियों का पक्ष
5:59 समाधान: एक कथा, एक दर्पण
6:18 समापन

▶ अगला एपिसोड: E12 पुरुकुत्स और नर्मदा: पाताल भेजा गया एक राजा
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #मान्धाता #भागवतपुराण #Mandhata #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (287/500)
```
सौभरि का पश्चाताप: जिसने इसे अपना पतन कहा, Saubhari's Regret: The Sage Who Called It His Fall, मान्धाता, Mandhata, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E12 पुरुकुत्स और नर्मदा: पाताल भेजा गया एक राजा
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
उसके पास पचास पत्नियाँ थीं। महल थे। संतानें थीं। 🔱 सौभरि का पश्चाताप: जिसने इसे अपना पतन कहा
पूरी कथा: सूर्यवंश कथा · एपिसोड 11 (Related video में लिंक)
#Shorts #सूर्यवंश #मान्धाता #पौराणिककथा
```

### E12 · पुरुकुत्स और नर्मदा: पाताल भेजा गया एक राजा

*Purukutsa and Narmada: A King Sent to the Underworld* · मान्धाता, भाग 6/7 · थंबनेल पर: **नागों का सौदा** (English: THE NAGAS' DEAL)

**YouTube title** (58/100)
```
पुरुकुत्स और नर्मदा: पाताल भेजा गया एक राजा | सूर्यवंश कथा
```
**YouTube description**
```
नागों के पास शक्ति थी। विष था। रत्न थे।
फिर भी एक युद्ध था… जो वे नहीं जीत सकते थे।
तो उन्होंने एक मनुष्य राजा को पाताल बुलाया। और उसे लेने भेजा… एक नदी को।

सूर्यवंश कथा · एपिसोड 12 / 84 · मान्धाता (भाग 6 / 7)
In this episode: Mandhata's son marries the river Narmada and fights the Gandharvas below the earth.

📜 स्रोत: श्रीमद्भागवत 9.7 · विष्णु पुराण, अंश 4 (विस्तृत कथा) · ऋग्वेद 4.42 (पुरुकुत्स और त्रसदस्यु)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:17 कथा का द्वार
0:36 पहला दृश्य: एक भ्रम, जो दूर करना ज़रूरी है
1:11 दूसरा दृश्य: पाताल का संकट
1:58 तीसरा दृश्य: नर्मदा
2:50 चौथा दृश्य: रसातल का युद्ध
3:32 पाँचवाँ दृश्य: वेद में एक नाम
4:21 छठा दृश्य: नर्मदा, जो आज भी बहती है
5:27 सातवाँ दृश्य: नर्मदा का मंत्र
6:23 समाधान: त्रिशंकु की ओर
6:45 समापन

▶ अगला एपिसोड: E13 मुचुकुंद: मांधाता का पुत्र जो युगों तक सोया
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #मान्धाता #भागवतपुराण #Mandhata #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (291/500)
```
पुरुकुत्स और नर्मदा: पाताल भेजा गया एक राजा, Purukutsa and Narmada: A King Sent to the Underworld, मान्धाता, Mandhata, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E13 मुचुकुंद: मांधाता का पुत्र जो युगों तक सोया
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
नागों के पास शक्ति थी। विष था। रत्न थे। 🔱 पुरुकुत्स और नर्मदा: पाताल भेजा गया एक राजा
पूरी कथा: सूर्यवंश कथा · एपिसोड 12 (Related video में लिंक)
#Shorts #सूर्यवंश #मान्धाता #पौराणिककथा
```

### E13 · मुचुकुंद: मांधाता का पुत्र जो युगों तक सोया

*Muchukunda: Mandhata's Son Who Slept for Ages* · मान्धाता, भाग 7/7 · थंबनेल पर: **उन्हें मत जगाना** (English: DON'T WAKE HIM)

**YouTube title** (58/100)
```
मुचुकुंद: मांधाता का पुत्र जो युगों तक सोया | सूर्यवंश कथा
```
**YouTube description**
```
एक गुफा में… एक राजा सो रहा था। युगों से।
और एक दिन… श्रीकृष्ण एक शत्रु को अपने पीछे दौड़ाते-दौड़ाते… जानबूझकर… उसी गुफा में ले आए।
शत्रु ने सोए हुए राजा को लात मारी।
और राजा ने आँखें खोलीं।

सूर्यवंश कथा · एपिसोड 13 / 84 · मान्धाता (भाग 7 / 7)
In this episode: Mandhata's son, his long sleep, and the day Krishna led Kalayavana into his cave.

📜 स्रोत: श्रीमद्भागवत 10.51 (और 10.52 का आरंभ)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:20 कथा का द्वार
0:42 पहला दृश्य: देवताओं का रक्षक
1:28 दूसरा दृश्य: सब चले गए
2:17 तीसरा दृश्य: नींद का वर
2:38 चौथा दृश्य: कालयवन
3:31 पाँचवाँ दृश्य: आँखें खुलीं
4:11 छठा दृश्य: साँप और चूहा
5:22 समाधान: दर्शन
6:20 समापन

▶ अगला एपिसोड: E14 वह राजा जिसने मरते समय रावण को शाप दिया
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #मान्धाता #भागवतपुराण #Mandhata #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (284/500)
```
मुचुकुंद: मांधाता का पुत्र जो युगों तक सोया, Muchukunda: Mandhata's Son Who Slept for Ages, मान्धाता, Mandhata, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E14 वह राजा जिसने मरते समय रावण को शाप दिया
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
एक गुफा में… एक राजा सो रहा था। युगों से। 🔱 मुचुकुंद: मांधाता का पुत्र जो युगों तक सोया
पूरी कथा: सूर्यवंश कथा · एपिसोड 13 (Related video में लिंक)
#Shorts #सूर्यवंश #मान्धाता #पौराणिककथा
```

### E14 · वह राजा जिसने मरते समय रावण को शाप दिया

*The King Who Cursed Ravana Before He Died* · त्रिशंकु, भाग 1/6 · थंबनेल पर: **अनरण्य का शाप** (English: ANARANYA'S CURSE)

**YouTube title** (54/100)
```
वह राजा जिसने मरते समय रावण को शाप दिया | सूर्यवंश कथा
```
**YouTube description**
```
रावण ने एक राजा को युद्ध में गिरा दिया।
राजा मर रहा था। उसकी सेना नष्ट हो चुकी थी।
और उसने अंतिम साँस में… रावण की ओर देखकर कहा…
"मेरे ही वंश में एक राजकुमार जन्म लेगा… और वह तुम्हें मारेगा।"

सूर्यवंश कथा · एपिसोड 14 / 84 · त्रिशंकु (भाग 1 / 6)
In this episode: Anaranya of Trishanku's line and his dying curse on Ravana.

📜 स्रोत: श्रीमद्भागवत 9.7 (वंश-रेखा) · वाल्मीकि रामायण, उत्तर कांड (रावण की दिग्विजय और अनरण्य का शाप)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:20 कथा का द्वार
0:45 पहला दृश्य: वंश में एक नाम
1:24 दूसरा दृश्य: रावण की दिग्विजय
2:14 तीसरा दृश्य: अयोध्या ने झुकना नहीं चुना
2:57 चौथा दृश्य: युद्ध
3:44 पाँचवाँ दृश्य: उपहास
4:19 छठा दृश्य: शाप
5:04 सातवाँ दृश्य: रावण के शाप
6:01 समाधान: शाप कब पूरा हुआ?
6:31 समापन

▶ अगला एपिसोड: E15 त्रिशंकु स्वर्ग क्यों नहीं पहुँचे
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #त्रिशंकु #भागवतपुराण #Trishanku #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (277/500)
```
वह राजा जिसने मरते समय रावण को शाप दिया, The King Who Cursed Ravana Before He Died, त्रिशंकु, Trishanku, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E15 त्रिशंकु स्वर्ग क्यों नहीं पहुँचे
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
रावण ने एक राजा को युद्ध में गिरा दिया। 🔱 वह राजा जिसने मरते समय रावण को शाप दिया
पूरी कथा: सूर्यवंश कथा · एपिसोड 14 (Related video में लिंक)
#Shorts #सूर्यवंश #त्रिशंकु #पौराणिककथा
```

### E15 · त्रिशंकु स्वर्ग क्यों नहीं पहुँचे

*Why Trishanku Never Reached Heaven* · त्रिशंकु, भाग 2/6 · थंबनेल पर: **सिर के बल** (English: HEAD FIRST)

**YouTube title** (48/100)
```
त्रिशंकु स्वर्ग क्यों नहीं पहुँचे | सूर्यवंश कथा
```
**YouTube description**
```
एक राजा… शरीर सहित स्वर्ग गया।
देवताओं ने उसे वहाँ से सिर के बल नीचे फेंक दिया।
और वह गिरा भी नहीं।
भागवत कहता है… वह आज भी आकाश में दिखाई देता है।

सूर्यवंश कथा · एपिसोड 15 / 84 · त्रिशंकु (भाग 2 / 6)
In this episode: The Bhagavata's two verses on Trishanku, read in full, and what 'still seen in the sky' means.

📜 स्रोत: श्रीमद्भागवत 9.7 (त्रिशंकु के दो श्लोक) · परंपरा (आकाश में त्रिशंकु तारामंडल) · आधुनिक हिंदी प्रयोग
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:16 कथा का द्वार
0:43 पहला दृश्य: दो श्लोक
1:23 दूसरा दृश्य: हर शब्द एक प्रश्न
2:23 तीसरा दृश्य: शरीर सहित स्वर्ग
3:10 चौथा दृश्य: सिर के बल
3:46 पाँचवाँ दृश्य: बीच में रुका हुआ
4:21 छठा दृश्य: "आज भी दिखाई देते हैं"
5:17 सातवाँ दृश्य: भागवत ने इतना कम क्यों कहा?
6:06 समाधान
6:31 समापन

▶ अगला एपिसोड: E16 त्रिशंकु के तीन पाप: नाम कहाँ से आया
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #त्रिशंकु #भागवतपुराण #Trishanku #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (264/500)
```
त्रिशंकु स्वर्ग क्यों नहीं पहुँचे, Why Trishanku Never Reached Heaven, त्रिशंकु, Trishanku, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E16 त्रिशंकु के तीन पाप: नाम कहाँ से आया
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
एक राजा… शरीर सहित स्वर्ग गया। 🔱 त्रिशंकु स्वर्ग क्यों नहीं पहुँचे
पूरी कथा: सूर्यवंश कथा · एपिसोड 15 (Related video में लिंक)
#Shorts #सूर्यवंश #त्रिशंकु #पौराणिककथा
```

### E16 · त्रिशंकु के तीन पाप: नाम कहाँ से आया

*Trishanku's 3 Sins: Where His Name Comes From* · त्रिशंकु, भाग 3/6 · थंबनेल पर: **तीन शंकु** (English: THREE THORNS)

**YouTube title** (51/100)
```
त्रिशंकु के तीन पाप: नाम कहाँ से आया | सूर्यवंश कथा
```
**YouTube description**
```
एक राजकुमार ने… विवाह-मंडप से… किसी और की दुल्हन उठा ली।
उसके पिता ने उसे राज्य से निकाल दिया।
और फिर… बारह वर्ष के अकाल में… उसी निकाले हुए राजकुमार ने… एक ऋषि के भूखे परिवार को बचाया।
एक ही व्यक्ति। पाप भी। पुण्य भी।

सूर्यवंश कथा · एपिसोड 16 / 84 · त्रिशंकु (भाग 3 / 6)
In this episode: The prince who stole a bride, fed a sage's family in famine, and killed a sacred cow.

📜 स्रोत: हरिवंश (हरिवंश पर्व, सत्यव्रत की कथा) · संदर्भ: श्रीमद्भागवत 9.7
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:22 कथा का द्वार
0:50 पहला दृश्य: विवाह-मंडप
1:28 दूसरा दृश्य: पिता का निर्णय
2:11 तीसरा दृश्य: बारह वर्ष का अकाल
2:43 चौथा दृश्य: गले में रस्सी
3:35 पाँचवाँ दृश्य: पेड़ पर टँगा भोजन
4:09 छठा दृश्य: तीसरा पाप
5:06 सातवाँ दृश्य: विश्वामित्र का ऋण
5:55 समाधान
6:20 समापन

▶ अगला एपिसोड: E17 वसिष्ठ के पुत्रों ने मना किया, विश्वामित्र ने हाँ कहा
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #त्रिशंकु #भागवतपुराण #Trishanku #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (278/500)
```
त्रिशंकु के तीन पाप: नाम कहाँ से आया, Trishanku's 3 Sins: Where His Name Comes From, त्रिशंकु, Trishanku, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E17 वसिष्ठ के पुत्रों ने मना किया, विश्वामित्र ने हाँ कहा
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
एक राजकुमार ने… विवाह-मंडप से… किसी और की दुल्हन उठा ली। 🔱 त्रिशंकु के तीन पाप: नाम कहाँ से आया
पूरी कथा: सूर्यवंश कथा · एपिसोड 16 (Related video में लिंक)
#Shorts #सूर्यवंश #त्रिशंकु #पौराणिककथा
```

### E17 · वसिष्ठ के पुत्रों ने मना किया, विश्वामित्र ने हाँ कहा

*Vasishtha's Sons Said No. Vishvamitra Said Yes.* · त्रिशंकु, भाग 4/6 · थंबनेल पर: **एक रात में चांडाल** (English: CURSED TO CHANDALA)

**YouTube title** (68/100)
```
वसिष्ठ के पुत्रों ने मना किया, विश्वामित्र ने हाँ कहा | सूर्यवंश कथा
```
**YouTube description**
```
रात को वह एक राजा था।
सुबह जब उठा… तो उसका रंग बदल चुका था। वस्त्र काले थे। आभूषण लोहे के। गले में श्मशान के फूलों की माला।
उसके मंत्री उसे देखकर भाग गए। प्रजा ने मुँह फेर लिया।
एक रात। एक शाप। और एक राजा… चांडाल।

सूर्यवंश कथा · एपिसोड 17 / 84 · त्रिशंकु (भाग 4 / 6)
In this episode: How Trishanku became an outcast and found the one sage who would help.

📜 स्रोत: वाल्मीकि रामायण, बाल कांड (त्रिशंकु की कथा, शतानंद द्वारा सुनाई गई) · संदर्भ: श्रीमद्भागवत 9.7
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:25 कथा का द्वार
1:00 पहला दृश्य: एक इच्छा
1:33 दूसरा दृश्य: गुरु ने कहा "असंभव"
2:06 तीसरा दृश्य: गुरु-पुत्रों के पास
2:46 चौथा दृश्य: त्रिशंकु का उत्तर
3:17 पाँचवाँ दृश्य: एक रात
4:01 छठा दृश्य: एक ही द्वार बचा
4:45 सातवाँ दृश्य: विश्वामित्र का वचन
5:29 आठवाँ दृश्य: कथा सुनाने वाला कौन था?
6:27 समाधान
6:51 समापन

▶ अगला एपिसोड: E18 विश्वामित्र ने एक राजा के लिए दूसरा स्वर्ग बनाया
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #त्रिशंकु #भागवतपुराण #Trishanku #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (297/500)
```
वसिष्ठ के पुत्रों ने मना किया, विश्वामित्र ने हाँ कहा, Vasishtha's Sons Said No. Vishvamitra Said Yes., त्रिशंकु, Trishanku, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E18 विश्वामित्र ने एक राजा के लिए दूसरा स्वर्ग बनाया
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
रात को वह एक राजा था। 🔱 वसिष्ठ के पुत्रों ने मना किया, विश्वामित्र ने हाँ कहा
पूरी कथा: सूर्यवंश कथा · एपिसोड 17 (Related video में लिंक)
#Shorts #सूर्यवंश #त्रिशंकु #पौराणिककथा
```

### E18 · विश्वामित्र ने एक राजा के लिए दूसरा स्वर्ग बनाया

*Vishvamitra Built a Second Heaven for 1 King* · त्रिशंकु, भाग 5/6 · थंबनेल पर: **नए तारे** (English: NEW STARS)

**YouTube title** (63/100)
```
विश्वामित्र ने एक राजा के लिए दूसरा स्वर्ग बनाया | सूर्यवंश कथा
```
**YouTube description**
```
देवताओं ने एक राजा को स्वर्ग में आने नहीं दिया।
तो एक ऋषि ने कहा… "ठीक है। मैं उसके लिए दूसरा स्वर्ग बना दूँगा।"
और उसने आकाश में… नए तारे जलाने शुरू कर दिए।
नए सप्तर्षि। नए नक्षत्र। और फिर… वह एक नया इंद्र बनाने वाला था।

सूर्यवंश कथा · एपिसोड 18 / 84 · त्रिशंकु (भाग 5 / 6)
In this episode: The sacrifice the gods refused, the fall, and the stars Vishvamitra made.

📜 स्रोत: वाल्मीकि रामायण, बाल कांड (त्रिशंकु का यज्ञ और नया स्वर्ग) · संदर्भ: श्रीमद्भागवत 9.7
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:22 कथा का द्वार
0:47 पहला दृश्य: निमंत्रण
1:19 दूसरा दृश्य: जो नहीं आए
2:10 तीसरा दृश्य: यज्ञ, और खाली आसन
2:41 चौथा दृश्य: "अपने तप से जाओ"
3:22 पाँचवाँ दृश्य: "उलटे गिरो"
4:00 छठा दृश्य: नया स्वर्ग
4:40 सातवाँ दृश्य: समझौता
5:24 आठवाँ दृश्य: तीन ग्रंथ, एक त्रिशंकु
6:38 समाधान: वचन, जो आधा पूरा हुआ
7:14 समापन

▶ अगला एपिसोड: E19 वसिष्ठ बनाम विश्वामित्र: झगड़ा कैसे शुरू हुआ
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #त्रिशंकु #भागवतपुराण #Trishanku #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (289/500)
```
विश्वामित्र ने एक राजा के लिए दूसरा स्वर्ग बनाया, Vishvamitra Built a Second Heaven for 1 King, त्रिशंकु, Trishanku, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E19 वसिष्ठ बनाम विश्वामित्र: झगड़ा कैसे शुरू हुआ
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
देवताओं ने एक राजा को स्वर्ग में आने नहीं दिया। 🔱 विश्वामित्र ने एक राजा के लिए दूसरा स्वर्ग बनाया
पूरी कथा: सूर्यवंश कथा · एपिसोड 18 (Related video में लिंक)
#Shorts #सूर्यवंश #त्रिशंकु #पौराणिककथा
```

### E19 · वसिष्ठ बनाम विश्वामित्र: झगड़ा कैसे शुरू हुआ

*Vasishtha vs Vishvamitra: How the Feud Began* · त्रिशंकु, भाग 6/6 · थंबनेल पर: **कामधेनु छीनी** (English: THE WISH COW)

**YouTube title** (59/100)
```
वसिष्ठ बनाम विश्वामित्र: झगड़ा कैसे शुरू हुआ | सूर्यवंश कथा
```
**YouTube description**
```
एक राजा ने… एक ऋषि पर… सारे दिव्य अस्त्र चला दिए।
अग्नि-अस्त्र। वरुण-अस्त्र। और अंत में… ब्रह्मास्त्र।
और ऋषि के हाथ में था… केवल एक लकड़ी का दंड।
हर अस्त्र… उस दंड में समा गया।

सूर्यवंश कथा · एपिसोड 19 / 84 · त्रिशंकु (भाग 6 / 6)
In this episode: The king who tried to take a cow from a sage, and became a sage to beat him.

📜 स्रोत: वाल्मीकि रामायण, बाल कांड (शबला की कथा और विश्वामित्र का ब्रह्मर्षि बनना) · श्रीमद्भागवत 9.15-16 (विश्वामित्र का वंश) · ऋग्वेद 3.62.10 (गायत्री मंत्र)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:19 कथा का द्वार
0:46 पहला दृश्य: एक राजा, जो ऋषि नहीं था
1:31 दूसरा दृश्य: वसिष्ठ का आतिथ्य
2:17 तीसरा दृश्य: माँग
3:10 चौथा दृश्य: बलपूर्वक
3:54 पाँचवाँ दृश्य: सेनाएँ जो गाय से जन्मीं
4:43 छठा दृश्य: ब्रह्मदंड
5:35 सातवाँ दृश्य: राजा से ब्रह्मर्षि
6:31 समाधान: गायत्री
6:55 समापन

▶ अगला एपिसोड: E20 हरिश्चंद्र का वरुण से सौदा: पहले पुत्र, फिर बलि
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #त्रिशंकु #भागवतपुराण #Trishanku #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (285/500)
```
वसिष्ठ बनाम विश्वामित्र: झगड़ा कैसे शुरू हुआ, Vasishtha vs Vishvamitra: How the Feud Began, त्रिशंकु, Trishanku, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E20 हरिश्चंद्र का वरुण से सौदा: पहले पुत्र, फिर बलि
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
एक राजा ने… एक ऋषि पर… सारे दिव्य अस्त्र चला दिए। 🔱 वसिष्ठ बनाम विश्वामित्र: झगड़ा कैसे शुरू हुआ
पूरी कथा: सूर्यवंश कथा · एपिसोड 19 (Related video में लिंक)
#Shorts #सूर्यवंश #त्रिशंकु #पौराणिककथा
```

### E20 · हरिश्चंद्र का वरुण से सौदा: पहले पुत्र, फिर बलि

*Harishchandra's Deal With Varuna: A Son, Then a Sacrifice* · राजा हरिश्चंद्र, भाग 1/7 · थंबनेल पर: **कीमत** (English: THE PRICE)

**YouTube title** (62/100)
```
हरिश्चंद्र का वरुण से सौदा: पहले पुत्र, फिर बलि | सूर्यवंश कथा
```
**YouTube description**
```
एक राजा… पुत्र के लिए तड़प रहा था।
उसने जल के देवता वरुण से कहा… "मुझे एक पुत्र दीजिए।"
और फिर उसने एक ऐसा वचन दिया… जिसे सुनकर रोंगटे खड़े हो जाते हैं…
"और उसी पुत्र से… मैं आपके लिए यज्ञ करूँगा। उसकी बलि दूँगा।"

सूर्यवंश कथा · एपिसोड 20 / 84 · राजा हरिश्चंद्र (भाग 1 / 7)
In this episode: A childless king's promise and the birth of Rohita.

📜 स्रोत: श्रीमद्भागवत 9.7 · ऐतरेय ब्राह्मण 7.13 (नारद के पुत्र-विषयक वचन, शुनःशेप-आख्यान का आरंभ)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:22 कथा का द्वार
0:55 पहला दृश्य: सौ रानियाँ, एक भी पुत्र नहीं
1:39 दूसरा दृश्य: नारद आए
2:27 तीसरा दृश्य: नारद की सलाह
3:03 चौथा दृश्य: वचन
3:49 पाँचवाँ दृश्य: "तथास्तु"
4:34 छठा दृश्य: वरुण का पहला आगमन
5:03 सातवाँ दृश्य: सत्यवादी का पहला असत्य?
5:53 समाधान
6:11 समापन

▶ अगला एपिसोड: E21 हरिश्चंद्र की पाँच टालमटोल: वरुण को दिया वचन
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #राजाहरिश्चंद्र #भागवतपुराण #Harishchandra #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (312/500)
```
हरिश्चंद्र का वरुण से सौदा: पहले पुत्र, फिर बलि, Harishchandra's Deal With Varuna: A Son, Then a Sacrifice, राजा हरिश्चंद्र, Harishchandra, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E21 हरिश्चंद्र की पाँच टालमटोल: वरुण को दिया वचन
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
एक राजा… पुत्र के लिए तड़प रहा था। 🔱 हरिश्चंद्र का वरुण से सौदा: पहले पुत्र, फिर बलि
पूरी कथा: सूर्यवंश कथा · एपिसोड 20 (Related video में लिंक)
#Shorts #सूर्यवंश #राजाहरिश्चंद्र #पौराणिककथा
```

### E21 · हरिश्चंद्र की पाँच टालमटोल: वरुण को दिया वचन

*Harishchandra's 5 Delays: The Son He Promised Varuna* · राजा हरिश्चंद्र, भाग 2/7 · थंबनेल पर: **देवता को टालना** (English: STALLING A GOD)

**YouTube title** (59/100)
```
हरिश्चंद्र की पाँच टालमटोल: वरुण को दिया वचन | सूर्यवंश कथा
```
**YouTube description**
```
एक देवता… पाँच बार एक राजा के द्वार पर आए।
हर बार राजा ने कहा… "थोड़ा और समय।"
और हर बार… देवता मान गए।
पर छठी बार… देवता नहीं आए। और जो आया… वह उससे भी भयानक था।

सूर्यवंश कथा · एपिसोड 21 / 84 · राजा हरिश्चंद्र (भाग 2 / 7)
In this episode: The five times Harishchandra put off Varuna, and the illness that followed.

📜 स्रोत: श्रीमद्भागवत 9.7 · ऐतरेय ब्राह्मण 7.14 (वही पाँच टालमटोल, राजा के कारणों सहित)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:19 कथा का द्वार
0:43 पहला दृश्य: पहली टालमटोल — दस दिन
1:17 दूसरा दृश्य: दूसरी टालमटोल — दाँत आने दो
1:44 तीसरा दृश्य: तीसरी टालमटोल — दाँत गिरने दो
2:25 चौथा दृश्य: चौथी टालमटोल — नए दाँत आने दो
2:54 पाँचवाँ दृश्य: पाँचवीं टालमटोल — कवच
3:30 छठा दृश्य: रोहित को पता चला
4:03 सातवाँ दृश्य: जलोदर
4:41 आठवाँ दृश्य: वरुण का पाश
5:39 समाधान: वरुण ने इतनी प्रतीक्षा क्यों की?
6:06 समापन

▶ अगला एपिसोड: E22 रोहित के छह वर्ष वन में: चलते रहो
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #राजाहरिश्चंद्र #भागवतपुराण #Harishchandra #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (304/500)
```
हरिश्चंद्र की पाँच टालमटोल: वरुण को दिया वचन, Harishchandra's 5 Delays: The Son He Promised Varuna, राजा हरिश्चंद्र, Harishchandra, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E22 रोहित के छह वर्ष वन में: चलते रहो
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
एक देवता… पाँच बार एक राजा के द्वार पर आए। 🔱 हरिश्चंद्र की पाँच टालमटोल: वरुण को दिया वचन
पूरी कथा: सूर्यवंश कथा · एपिसोड 21 (Related video में लिंक)
#Shorts #सूर्यवंश #राजाहरिश्चंद्र #पौराणिककथा
```

### E22 · रोहित के छह वर्ष वन में: चलते रहो

*Rohita's 6 Years in the Forest: 'Keep Walking'* · राजा हरिश्चंद्र, भाग 3/7 · थंबनेल पर: **चरैवेति** (English: CHARAIVETI)

**YouTube title** (48/100)
```
रोहित के छह वर्ष वन में: चलते रहो | सूर्यवंश कथा
```
**YouTube description**
```
"जो बैठा है… उसका भाग्य भी बैठ जाता है।
जो खड़ा होता है… उसका भाग्य भी खड़ा होता है।
जो सोता है… उसका भाग्य सो जाता है।
और जो चलता है… उसका भाग्य भी चलता है।

सूर्यवंश कथा · एपिसोड 22 / 84 · राजा हरिश्चंद्र (भाग 3 / 7)
In this episode: The prince who ran, and Indra's verses telling him not to go home.

📜 स्रोत: श्रीमद्भागवत 9.7 · ऐतरेय ब्राह्मण 7.15 (इंद्र के "चरैवेति" श्लोक)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:30 कथा का द्वार
0:57 पहला दृश्य: वन का एकांत
1:31 दूसरा दृश्य: पिता बीमार हैं
2:05 तीसरा दृश्य: एक ब्राह्मण रास्ता रोकता है
2:44 चौथा दृश्य: पहला श्लोक — बैठे का भाग्य
3:22 पाँचवाँ दृश्य: युग चलने में हैं
3:57 छठा दृश्य: शहद और सूर्य
4:44 सातवाँ दृश्य: छठा वर्ष
5:06 आठवाँ दृश्य: "इंद्र चलने वाले का मित्र है"
6:03 समाधान: चरैवेति आज
6:26 समापन

▶ अगला एपिसोड: E23 शुनःशेप: वह बालक जो दूसरे की जगह मरने के लिए खरीदा गया
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #राजाहरिश्चंद्र #भागवतपुराण #Harishchandra #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (287/500)
```
रोहित के छह वर्ष वन में: चलते रहो, Rohita's 6 Years in the Forest: 'Keep Walking', राजा हरिश्चंद्र, Harishchandra, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E23 शुनःशेप: वह बालक जो दूसरे की जगह मरने के लिए खरीदा गया
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
"जो बैठा है… उसका भाग्य भी बैठ जाता है। 🔱 रोहित के छह वर्ष वन में: चलते रहो
पूरी कथा: सूर्यवंश कथा · एपिसोड 22 (Related video में लिंक)
#Shorts #सूर्यवंश #राजाहरिश्चंद्र #पौराणिककथा
```

### E23 · शुनःशेप: वह बालक जो दूसरे की जगह मरने के लिए खरीदा गया

*Shunahshepha: The Boy Bought to Die in a Prince's Place* · राजा हरिश्चंद्र, भाग 4/7 · थंबनेल पर: **पिता ने बेचा** (English: SOLD BY HIS FATHER)

**YouTube title** (69/100)
```
शुनःशेप: वह बालक जो दूसरे की जगह मरने के लिए खरीदा गया | सूर्यवंश कथा
```
**YouTube description**
```
एक बालक… यज्ञ के खंभे से बँधा था।
कोई उसे बाँधने को तैयार नहीं था। तो उसके पिता ने… सौ गायें और लेकर… उसे बाँधा।
कोई उसे मारने को तैयार नहीं था। तो उसके पिता ने… सौ गायें और लेकर… छुरी तेज़ करनी शुरू की।
और उस बालक ने… आँखें बंद कीं… और देवताओं को पुकारा।

सूर्यवंश कथा · एपिसोड 23 / 84 · राजा हरिश्चंद्र (भाग 4 / 7)
In this episode: The boy bought from Ajigarta, his prayers at the post, and how he became Devarata.

📜 स्रोत: श्रीमद्भागवत 9.7 (यज्ञ) · 9.16 (देवरात) · ऐतरेय ब्राह्मण 7.15-18 (शुनःशेप-आख्यान) · वाल्मीकि रामायण, बाल कांड (अलग संस्करण)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:24 कथा का द्वार
0:50 पहला दृश्य: तीन पुत्र, एक सौदा
1:38 दूसरा दृश्य: यज्ञ की तैयारी
2:09 तीसरा दृश्य: कोई बाँधने को तैयार नहीं
2:56 चौथा दृश्य: देवताओं को पुकार
3:31 पाँचवाँ दृश्य: एक-एक बंधन
4:14 छठा दृश्य: "तुम छुरी लेकर खड़े थे"
4:41 सातवाँ दृश्य: देवरात
5:32 आठवाँ दृश्य: शुनःशेप का पहला प्रश्न
6:30 समाधान: एक कथा, दो रामायण
7:00 समापन

▶ अगला एपिसोड: E24 दूसरा हरिश्चंद्र, भाग 1: जिसने राज्य दान कर दिया
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #राजाहरिश्चंद्र #भागवतपुराण #Harishchandra #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (317/500)
```
शुनःशेप: वह बालक जो दूसरे की जगह मरने के लिए खरीदा गया, Shunahshepha: The Boy Bought to Die in a Prince's Place, राजा हरिश्चंद्र, Harishchandra, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E24 दूसरा हरिश्चंद्र, भाग 1: जिसने राज्य दान कर दिया
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
एक बालक… यज्ञ के खंभे से बँधा था। 🔱 शुनःशेप: वह बालक जो दूसरे की जगह मरने के लिए खरीदा गया
पूरी कथा: सूर्यवंश कथा · एपिसोड 23 (Related video में लिंक)
#Shorts #सूर्यवंश #राजाहरिश्चंद्र #पौराणिककथा
```

### E24 · दूसरा हरिश्चंद्र, भाग 1: जिसने राज्य दान कर दिया

*The Other Harishchandra, Part 1: He Gave Away His Kingdom* · राजा हरिश्चंद्र, भाग 5/7 · थंबनेल पर: **भागवत में नहीं** (English: NOT IN BHAGAVATA)

**YouTube title** (63/100)
```
दूसरा हरिश्चंद्र, भाग 1: जिसने राज्य दान कर दिया | सूर्यवंश कथा
```
**YouTube description**
```
एक राजा ने… एक वचन के लिए… अपना पूरा राज्य दान कर दिया।
फिर ऋषि ने कहा… "अब दक्षिणा दो।"
राजा के पास कुछ नहीं बचा था। न राज्य। न धन। न घर।
तो उसने अपनी पत्नी को बेचा। अपने पुत्र को बेचा।

सूर्यवंश कथा · एपिसोड 24 / 84 · राजा हरिश्चंद्र (भाग 5 / 7)
In this episode: The truth-test story most people know, and why it comes from a different Purana.

📜 स्रोत: मार्कंडेय पुराण, अध्याय 7-8 (हरिश्चंद्रोपाख्यान) · यह कथा भागवत में नहीं है
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:23 कथा का द्वार
0:51 पहला दृश्य: वन में रोती स्त्रियाँ
1:27 दूसरा दृश्य: एक क्रोध का क्षण
1:59 तीसरा दृश्य: "जो माँगें, वह दूँगा"
2:39 चौथा दृश्य: दक्षिणा
3:32 पाँचवाँ दृश्य: काशी
4:04 छठा दृश्य: पत्नी ने कहा, "मुझे बेच दीजिए"
4:46 सातवाँ दृश्य: और अभी भी कम था
5:10 आठवाँ दृश्य: काशी किसी राजा की क्यों नहीं?
6:04 समाधान: यह परीक्षा क्यों?
6:32 समापन

▶ अगला एपिसोड: E25 दूसरा हरिश्चंद्र, भाग 2: श्मशान
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #राजाहरिश्चंद्र #भागवतपुराण #Harishchandra #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (313/500)
```
दूसरा हरिश्चंद्र, भाग 1: जिसने राज्य दान कर दिया, The Other Harishchandra, Part 1: He Gave Away His Kingdom, राजा हरिश्चंद्र, Harishchandra, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E25 दूसरा हरिश्चंद्र, भाग 2: श्मशान
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
एक राजा ने… एक वचन के लिए… अपना पूरा राज्य दान कर दिया। 🔱 दूसरा हरिश्चंद्र, भाग 1: जिसने राज्य दान कर दिया
पूरी कथा: सूर्यवंश कथा · एपिसोड 24 (Related video में लिंक)
#Shorts #सूर्यवंश #राजाहरिश्चंद्र #पौराणिककथा
```

### E25 · दूसरा हरिश्चंद्र, भाग 2: श्मशान

*The Other Harishchandra, Part 2: The Cremation Ground* · राजा हरिश्चंद्र, भाग 6/7 · थंबनेल पर: **अपना ही पुत्र** (English: HIS OWN SON)

**YouTube title** (46/100)
```
दूसरा हरिश्चंद्र, भाग 2: श्मशान | सूर्यवंश कथा
```
**YouTube description**
```
आधी रात। श्मशान।
एक स्त्री आई… अपने मृत पुत्र को गोद में लिए। चिता के लिए।
और श्मशान के रखवाले ने कहा… "पहले कर दो।"
स्त्री ने उसकी ओर देखा। और पहचान लिया।

सूर्यवंश कथा · एपिसोड 25 / 84 · राजा हरिश्चंद्र (भाग 6 / 7)
In this episode: Kashi, the sale of his wife and son, Rohita's death, and the end of the test.

📜 स्रोत: मार्कंडेय पुराण, अध्याय 8 (हरिश्चंद्रोपाख्यान) · गांधी, "सत्य के प्रयोग" (आत्मकथा), भाग 1 · यह कथा भागवत में नहीं है
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:22 कथा का द्वार
0:41 पहला दृश्य: स्वयं को बेचा
1:27 दूसरा दृश्य: श्मशान का रखवाला
2:04 तीसरा दृश्य: साँप
2:43 चौथा दृश्य: "कर दो"
3:14 पाँचवाँ दृश्य: फिर भी कर
4:15 छठा दृश्य: देवता प्रकट हुए
4:47 सातवाँ दृश्य: प्रजा के बिना नहीं
5:35 आठवाँ दृश्य: हरिश्चंद्र घाट
6:28 समाधान: एक बालक, जो रोया
7:08 समापन

▶ अगला एपिसोड: E26 दो ऋषि एक राजा के लिए पक्षी बनकर लड़े
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #राजाहरिश्चंद्र #भागवतपुराण #Harishchandra #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (292/500)
```
दूसरा हरिश्चंद्र, भाग 2: श्मशान, The Other Harishchandra, Part 2: The Cremation Ground, राजा हरिश्चंद्र, Harishchandra, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E26 दो ऋषि एक राजा के लिए पक्षी बनकर लड़े
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
आधी रात। श्मशान। 🔱 दूसरा हरिश्चंद्र, भाग 2: श्मशान
पूरी कथा: सूर्यवंश कथा · एपिसोड 25 (Related video में लिंक)
#Shorts #सूर्यवंश #राजाहरिश्चंद्र #पौराणिककथा
```

### E26 · दो ऋषि एक राजा के लिए पक्षी बनकर लड़े

*Two Sages Fought as Birds Over 1 King* · राजा हरिश्चंद्र, भाग 7/7 · थंबनेल पर: **वर्षों का युद्ध** (English: YEARS OF WAR)

**YouTube title** (52/100)
```
दो ऋषि एक राजा के लिए पक्षी बनकर लड़े | सूर्यवंश कथा
```
**YouTube description**
```
दो ऋषि।
एक ने दूसरे को शाप दिया… "तुम बगुला बन जाओ।"
दूसरे ने उत्तर में शाप दिया… "और तुम आडी पक्षी।"
और फिर… दो विशाल पक्षी… आकाश में भिड़ गए। पर्वत हिले। समुद्र उफने। और यह युद्ध… वर्षों चला।

सूर्यवंश कथा · एपिसोड 26 / 84 · राजा हरिश्चंद्र (भाग 7 / 7)
In this episode: Vasishtha and Vishvamitra's years-long battle in bird form, and who started it.

📜 स्रोत: श्रीमद्भागवत 9.7 (युद्ध का उल्लेख) · मार्कंडेय पुराण, अध्याय 9 (आडी-बक युद्ध का विस्तार)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:22 कथा का द्वार
0:44 पहला दृश्य: भागवत की एक पंक्ति
1:22 दूसरा दृश्य: जल से लौटे वसिष्ठ
2:05 तीसरा दृश्य: शाप
2:38 चौथा दृश्य: उत्तर में शाप
3:14 पाँचवाँ दृश्य: आकाश का युद्ध
3:58 छठा दृश्य: ब्रह्मा आए
4:30 सातवाँ दृश्य: एक झगड़ा, पूरी शृंखला में
5:27 आठवाँ दृश्य: "बक-वृत्ति"
6:23 समाधान
6:52 समापन

▶ अगला एपिसोड: E27 रोहित से बाहुक तक: सूर्यवंश ने अयोध्या कैसे खोई
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #राजाहरिश्चंद्र #भागवतपुराण #Harishchandra #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (282/500)
```
दो ऋषि एक राजा के लिए पक्षी बनकर लड़े, Two Sages Fought as Birds Over 1 King, राजा हरिश्चंद्र, Harishchandra, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E27 रोहित से बाहुक तक: सूर्यवंश ने अयोध्या कैसे खोई
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
दो ऋषि। 🔱 दो ऋषि एक राजा के लिए पक्षी बनकर लड़े
पूरी कथा: सूर्यवंश कथा · एपिसोड 26 (Related video में लिंक)
#Shorts #सूर्यवंश #राजाहरिश्चंद्र #पौराणिककथा
```

### E27 · रोहित से बाहुक तक: सूर्यवंश ने अयोध्या कैसे खोई

*From Rohita to Bahuka: How the Sun Line Lost Ayodhya* · राजा सगर, भाग 1/7 · थंबनेल पर: **निकाल दिए गए** (English: DRIVEN OUT)

**YouTube title** (62/100)
```
रोहित से बाहुक तक: सूर्यवंश ने अयोध्या कैसे खोई | सूर्यवंश कथा
```
**YouTube description**
```
इक्ष्वाकु का वंश। मांधाता का वंश। हरिश्चंद्र का वंश।
और एक दिन… इसी वंश के एक राजा को… अपनी ही अयोध्या छोड़कर भागना पड़ा।
शत्रुओं ने राज्य छीन लिया। और राजा… अपनी गर्भवती रानी के साथ… वन में चल बसे।
सूर्यवंश… लगभग समाप्त हो गया था।

सूर्यवंश कथा · एपिसोड 27 / 84 · राजा सगर (भाग 1 / 7)
In this episode: The kings after Harishchandra, the founder of Champapuri, and the exile of Bahuka.

📜 स्रोत: श्रीमद्भागवत 9.8 (वंश-रेखा और बाहुक का पराजय) · 9.15-9.16 और 9.23 (हैहय वंश) · विष्णु पुराण, अंश 4 · परंपरा (रोहतास)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:23 कथा का द्वार
0:49 पहला दृश्य: रोहित के बाद
1:38 दूसरा दृश्य: चंपा की नगरी
2:17 तीसरा दृश्य: चार नाम, एक ढलान
3:12 चौथा दृश्य: बाहुक
3:40 पाँचवाँ दृश्य: शत्रु कौन थे?
4:33 छठा दृश्य: वन की ओर
5:14 सातवाँ दृश्य: वन में मृत्यु
5:52 आठवाँ दृश्य: "रुको"
6:25 समाधान
6:40 समापन

▶ अगला एपिसोड: E28 सगर: वह राजा जो विष के साथ जन्मा
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #राजासगर #भागवतपुराण #KingSagara #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (293/500)
```
रोहित से बाहुक तक: सूर्यवंश ने अयोध्या कैसे खोई, From Rohita to Bahuka: How the Sun Line Lost Ayodhya, राजा सगर, Sagara, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E28 सगर: वह राजा जो विष के साथ जन्मा
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
इक्ष्वाकु का वंश। मांधाता का वंश। हरिश्चंद्र का वंश। 🔱 रोहित से बाहुक तक: सूर्यवंश ने अयोध्या कैसे खोई
पूरी कथा: सूर्यवंश कथा · एपिसोड 27 (Related video में लिंक)
#Shorts #सूर्यवंश #राजासगर #पौराणिककथा
```

### E28 · सगर: वह राजा जो विष के साथ जन्मा

*Sagara: The King Born With Poison in His Body* · राजा सगर, भाग 2/7 · थंबनेल पर: **स-गर** (English: SA-GARA)

**YouTube title** (47/100)
```
सगर: वह राजा जो विष के साथ जन्मा | सूर्यवंश कथा
```
**YouTube description**
```
एक गर्भवती रानी को… उसकी सौतों ने विष दिया।
ताकि गर्भ में पलता बालक… कभी जन्म न ले।
पर बालक जन्मा।
और जन्मा… उसी विष के साथ।

सूर्यवंश कथा · एपिसोड 28 / 84 · राजा सगर (भाग 2 / 7)
In this episode: The pyre that Aurva stopped, the co-wives' poison, and the name it gave the child.

📜 स्रोत: श्रीमद्भागवत 9.8 · महाभारत, आदि पर्व (और्व की कथा) · विष्णु पुराण, अंश 4 (संस्कार और शिक्षा)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:20 कथा का द्वार
0:43 पहला दृश्य: आश्रम में ईर्ष्या
1:26 दूसरा दृश्य: भोजन में विष
1:59 तीसरा दृश्य: विष के साथ जन्म
2:38 चौथा दृश्य: और्व कौन थे?
3:27 पाँचवाँ दृश्य: और्व की अग्नि
4:12 छठा दृश्य: दो पीड़ित, एक शत्रु
4:44 सातवाँ दृश्य: आश्रम में शिक्षा
5:21 आठवाँ दृश्य: जन्म का घाव, जीवन की शक्ति
5:57 समाधान
6:15 समापन

▶ अगला एपिसोड: E29 सगर की विजय: उसने शत्रुओं के सिर क्यों मुँडवाए
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #राजासगर #भागवतपुराण #KingSagara #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (271/500)
```
सगर: वह राजा जो विष के साथ जन्मा, Sagara: The King Born With Poison in His Body, राजा सगर, Sagara, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E29 सगर की विजय: उसने शत्रुओं के सिर क्यों मुँडवाए
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
एक गर्भवती रानी को… उसकी सौतों ने विष दिया। 🔱 सगर: वह राजा जो विष के साथ जन्मा
पूरी कथा: सूर्यवंश कथा · एपिसोड 28 (Related video में लिंक)
#Shorts #सूर्यवंश #राजासगर #पौराणिककथा
```

### E29 · सगर की विजय: उसने शत्रुओं के सिर क्यों मुँडवाए

*Sagara's Conquests: Why He Shaved His Enemies' Heads* · राजा सगर, भाग 3/7 · थंबनेल पर: **छोड़ा, पर चिह्नित** (English: SPARED, MARKED)

**YouTube title** (61/100)
```
सगर की विजय: उसने शत्रुओं के सिर क्यों मुँडवाए | सूर्यवंश कथा
```
**YouTube description**
```
एक राजा ने… अपने पिता का राज्य छीनने वालों को… युद्ध में हरा दिया।
वे सब उसके सामने थे। घुटनों पर। उसका सबसे बड़ा प्रतिशोध… एक तलवार की दूरी पर।
और उसने… उन्हें मारा नहीं।
उसने उनके… सिर मुँडवा दिए।

सूर्यवंश कथा · एपिसोड 29 / 84 · राजा सगर (भाग 3 / 7)
In this episode: Sagara retakes the kingdom and, at Aurva's word, spares the defeated.

📜 स्रोत: श्रीमद्भागवत 9.8 · विष्णु पुराण, अंश 4 (विस्तृत विवरण और वसिष्ठ की भूमिका)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:21 कथा का द्वार
0:48 पहला दृश्य: आश्रम से रणभूमि तक
1:26 दूसरा दृश्य: शत्रुओं के नाम
1:59 तीसरा दृश्य: तलवार उठी… और रुकी
2:41 चौथा दृश्य: मुंडन और वेश
3:21 पाँचवाँ दृश्य: विष्णु पुराण का अंतर
4:08 छठा दृश्य: इतिहास की परछाइयाँ
4:48 सातवाँ दृश्य: अयोध्या लौटी
5:21 आठवाँ दृश्य: अगला लक्ष्य
5:56 समाधान
6:15 समापन

▶ अगला एपिसोड: E30 सगर की दो रानियाँ: एक पुत्र या साठ हज़ार
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #राजासगर #भागवतपुराण #KingSagara #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (292/500)
```
सगर की विजय: उसने शत्रुओं के सिर क्यों मुँडवाए, Sagara's Conquests: Why He Shaved His Enemies' Heads, राजा सगर, Sagara, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E30 सगर की दो रानियाँ: एक पुत्र या साठ हज़ार
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
एक राजा ने… अपने पिता का राज्य छीनने वालों को… युद्ध में हरा दिया। 🔱 सगर की विजय: उसने शत्रुओं के सिर क्यों मुँडवाए
पूरी कथा: सूर्यवंश कथा · एपिसोड 29 (Related video में लिंक)
#Shorts #सूर्यवंश #राजासगर #पौराणिककथा
```

### E30 · सगर की दो रानियाँ: एक पुत्र या साठ हज़ार

*Sagara's 2 Queens: 1 Son or 60,000* · राजा सगर, भाग 4/7 · थंबनेल पर: **तुंबी** (English: THE GOURD)

**YouTube title** (55/100)
```
सगर की दो रानियाँ: एक पुत्र या साठ हज़ार | सूर्यवंश कथा
```
**YouTube description**
```
एक ऋषि ने दो रानियों से कहा…
"तुम में से एक को एक पुत्र मिलेगा… जो वंश चलाएगा।
और दूसरी को… साठ हज़ार पुत्र मिलेंगे।
चुनो।"

सूर्यवंश कथा · एपिसोड 30 / 84 · राजा सगर (भाग 4 / 7)
In this episode: Sumati and Keshini's boon, and Indra stealing the sacrificial horse.

📜 स्रोत: श्रीमद्भागवत 9.8 (दो रानियाँ, इंद्र द्वारा घोड़े की चोरी) · 4.19 (पृथु का घोड़ा) · वाल्मीकि रामायण, बाल कांड (भृगु का वर, तुंबी से जन्म) · महाभारत, आदि पर्व (विनता-कद्रू, गरुड़)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:17 कथा का द्वार
0:42 पहला दृश्य: दो रानियाँ
1:21 दूसरा दृश्य: भृगु का आश्रम
1:55 तीसरा दृश्य: वर, और एक चुनाव
2:41 चौथा दृश्य: एक तुंबी
3:21 पाँचवाँ दृश्य: साठ हज़ार भाई
3:51 छठा दृश्य: घोड़ा ग़ायब
4:11 सातवाँ दृश्य: इंद्र घोड़े क्यों चुराते थे?
5:04 आठवाँ दृश्य: "घोड़ा खोजो"
5:32 नौवाँ दृश्य: गरुड़ की बहन
6:33 समाधान
6:42 समापन

▶ अगला एपिसोड: E31 साठ हज़ार राजकुमारों ने कपिल को चोर कहा
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #राजासगर #भागवतपुराण #KingSagara #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (268/500)
```
सगर की दो रानियाँ: एक पुत्र या साठ हज़ार, Sagara's 2 Queens: 1 Son or 60,000, राजा सगर, Sagara, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E31 साठ हज़ार राजकुमारों ने कपिल को चोर कहा
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
एक ऋषि ने दो रानियों से कहा… 🔱 सगर की दो रानियाँ: एक पुत्र या साठ हज़ार
पूरी कथा: सूर्यवंश कथा · एपिसोड 30 (Related video में लिंक)
#Shorts #सूर्यवंश #राजासगर #पौराणिककथा
```

### E31 · साठ हज़ार राजकुमारों ने कपिल को चोर कहा

*60,000 Princes Called Kapila a Thief* · राजा सगर, भाग 5/7 · थंबनेल पर: **एक ग़लत शब्द** (English: ONE WRONG WORD)

**YouTube title** (54/100)
```
साठ हज़ार राजकुमारों ने कपिल को चोर कहा | सूर्यवंश कथा
```
**YouTube description**
```
साठ हज़ार राजकुमार।
उन्हें अपना खोया घोड़ा मिला। और उसके पास… एक ऋषि बैठे थे। आँखें बंद।
राजकुमार चिल्लाए… "यही है चोर!"
और अगले ही क्षण… साठ हज़ार राजकुमार… राख हो गए।

सूर्यवंश कथा · एपिसोड 31 / 84 · राजा सगर (भाग 5 / 7)
In this episode: The digging, the horse beside Kapila, and the Bhagavata's line on who burned them.

📜 स्रोत: श्रीमद्भागवत 9.8 · 3.24-33 (कपिल और देवहूति) · वाल्मीकि रामायण, बाल कांड (तुलना) · परंपरा (गंगासागर, कपिल मुनि मंदिर)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:19 कथा का द्वार
0:44 पहला दृश्य: धरती खोदी गई
1:26 दूसरा दृश्य: उत्तर-पूर्व में
1:53 तीसरा दृश्य: कपिल कौन थे?
2:30 चौथा दृश्य: "यही चोर है"
3:07 पाँचवाँ दृश्य: आग
3:27 छठा दृश्य: भागवत की वह पंक्ति
4:13 सातवाँ दृश्य: वाल्मीकि से तुलना
4:53 आठवाँ दृश्य: गंगासागर
5:38 नौवाँ दृश्य: कपिल का एक उपदेश
6:30 समाधान
6:53 समापन

▶ अगला एपिसोड: E32 असमंजस: वह क्रूर राजकुमार जो भीतर से योगी था
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #राजासगर #भागवतपुराण #KingSagara #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (269/500)
```
साठ हज़ार राजकुमारों ने कपिल को चोर कहा, 60,000 Princes Called Kapila a Thief, राजा सगर, Sagara, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E32 असमंजस: वह क्रूर राजकुमार जो भीतर से योगी था
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
साठ हज़ार राजकुमार। 🔱 साठ हज़ार राजकुमारों ने कपिल को चोर कहा
पूरी कथा: सूर्यवंश कथा · एपिसोड 31 (Related video में लिंक)
#Shorts #सूर्यवंश #राजासगर #पौराणिककथा
```

### E32 · असमंजस: वह क्रूर राजकुमार जो भीतर से योगी था

*Asamanjasa: The Cruel Prince Who Was Secretly a Yogi* · राजा सगर, भाग 6/7 · थंबनेल पर: **जान-बूझकर निकाला गया** (English: EXILED ON PURPOSE)

**YouTube title** (59/100)
```
असमंजस: वह क्रूर राजकुमार जो भीतर से योगी था | सूर्यवंश कथा
```
**YouTube description**
```
अयोध्या का एक राजकुमार… खेलते हुए बच्चों को पकड़ता… और उन्हें सरयू नदी में फेंक देता।
प्रजा डर से काँपती थी। माता-पिता अपने बच्चों को घर में छिपाते थे।
और फिर राजा ने… अपने ही पुत्र को… राज्य से निकाल दिया।
पर भागवत कहता है… वह राजकुमार क्रूर नहीं था। वह एक योगी था।

सूर्यवंश कथा · एपिसोड 32 / 84 · राजा सगर (भाग 6 / 7)
In this episode: Why Sagara's son threw children in the Sarayu, and what he did before leaving.

📜 स्रोत: श्रीमद्भागवत 9.8 · वाल्मीकि रामायण, बाल कांड और अयोध्या कांड (तुलना)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:25 कथा का द्वार
0:56 पहला दृश्य: पिछले जन्म का योगी
1:35 दूसरा दृश्य: एक योजना
2:10 तीसरा दृश्य: बुरा आचरण
2:52 चौथा दृश्य: पिता का निर्णय
3:28 पाँचवाँ दृश्य: जाते-जाते
4:05 छठा दृश्य: सगर का पछतावा
4:35 सातवाँ दृश्य: वाल्मीकि का असमंजस
5:18 आठवाँ दृश्य: असमंजस का पुत्र
5:48 नौवाँ दृश्य: संग का रंग
6:42 समाधान
6:57 समापन

▶ अगला एपिसोड: E33 अंशुमान की कपिल से प्रार्थना
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #राजासगर #भागवतपुराण #KingSagara #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (290/500)
```
असमंजस: वह क्रूर राजकुमार जो भीतर से योगी था, Asamanjasa: The Cruel Prince Who Was Secretly a Yogi, राजा सगर, Sagara, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E33 अंशुमान की कपिल से प्रार्थना
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
अयोध्या का एक राजकुमार… खेलते हुए बच्चों को पकड़ता… और उन्हें सरयू नदी में फेंक देता। 🔱 असमंजस: वह क्रूर राजकुमार जो भीतर से योगी था
पूरी कथा: सूर्यवंश कथा · एपिसोड 32 (Related video में लिंक)
#Shorts #सूर्यवंश #राजासगर #पौराणिककथा
```

### E33 · अंशुमान की कपिल से प्रार्थना

*Anshuman's Prayer to Kapila* · राजा सगर, भाग 7/7 · थंबनेल पर: **घोड़ा लौटा** (English: THE HORSE RETURNED)

**YouTube title** (43/100)
```
अंशुमान की कपिल से प्रार्थना | सूर्यवंश कथा
```
**YouTube description**
```
साठ हज़ार राजकुमार यहाँ आए थे। हथियार उठाए। चिल्लाते हुए… "चोर!"
और वे राख हो गए।
अब उसी स्थान पर… एक अकेला युवक आया। न हथियार। न क्रोध।
उसने हाथ जोड़े। और बोला… "हे प्रभु…"

सूर्यवंश कथा · एपिसोड 33 / 84 · राजा सगर (भाग 7 / 7)
In this episode: The grandson who prayed instead of accusing, and the condition Kapila set.

📜 स्रोत: श्रीमद्भागवत 9.8 (अंशुमान की स्तुति, कपिल का उत्तर, सगर का यज्ञ और मुक्ति) · वाल्मीकि रामायण, बाल कांड (गरुड़ का संदेश)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:20 कथा का द्वार
0:43 पहला दृश्य: वही रास्ता
1:27 दूसरा दृश्य: चुनाव
2:00 तीसरा दृश्य: प्रार्थना, पहला भाग
2:43 चौथा दृश्य: प्रार्थना, दूसरा भाग
3:18 पाँचवाँ दृश्य: कपिल का उत्तर
3:53 छठा दृश्य: गंगा कहाँ?
4:30 सातवाँ दृश्य: सगर का यज्ञ पूरा हुआ
4:57 आठवाँ दृश्य: सगर की मुक्ति
5:38 नौवाँ दृश्य: "सागर" नाम कहाँ से आया?
6:35 समाधान
6:52 समापन

▶ अगला एपिसोड: E34 अंशुमान और दिलीप: गंगा लाने में असफल दो राजा
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #राजासगर #भागवतपुराण #KingSagara #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (249/500)
```
अंशुमान की कपिल से प्रार्थना, Anshuman's Prayer to Kapila, राजा सगर, Sagara, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E34 अंशुमान और दिलीप: गंगा लाने में असफल दो राजा
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
साठ हज़ार राजकुमार यहाँ आए थे। हथियार उठाए। चिल्लाते हुए… "चोर!" 🔱 अंशुमान की कपिल से प्रार्थना
पूरी कथा: सूर्यवंश कथा · एपिसोड 33 (Related video में लिंक)
#Shorts #सूर्यवंश #राजासगर #पौराणिककथा
```

### E34 · अंशुमान और दिलीप: गंगा लाने में असफल दो राजा

*Anshuman and Dilipa: 2 Kings Who Failed to Bring Ganga* · भगीरथ, भाग 1/8 · थंबनेल पर: **दोनों हार गए** (English: BOTH DIED TRYING)

**YouTube title** (59/100)
```
अंशुमान और दिलीप: गंगा लाने में असफल दो राजा | सूर्यवंश कथा
```
**YouTube description**
```
एक राजा ने… जीवन भर तप किया। एक ही लक्ष्य के लिए।
गंगा को स्वर्ग से पृथ्वी पर लाना।
वह असफल रहा। और मर गया।
उसके पुत्र ने वही तप किया। वही लक्ष्य।

सूर्यवंश कथा · एपिसोड 34 / 84 · भगीरथ (भाग 1 / 8)
In this episode: Two generations of tapas that did not work.

📜 स्रोत: श्रीमद्भागवत 9.9 (अंशुमान और दिलीप का तप) · वाल्मीकि रामायण, बाल कांड (गंगा हिमवान की पुत्री) · परंपरा (आकाशगंगा)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:20 कथा का द्वार
0:50 पहला दृश्य: एक अधूरा काम
1:24 दूसरा दृश्य: गंगा कहाँ थीं?
2:04 तीसरा दृश्य: अंशुमान का तप
2:37 चौथा दृश्य: अंशुमान की मृत्यु
3:15 पाँचवाँ दृश्य: पिता का अधूरा काम, पुत्र के कंधों पर
3:39 छठा दृश्य: एक नाम, दो राजा
4:17 सातवाँ दृश्य: दिलीप भी असफल
4:40 आठवाँ दृश्य: असफलता का अर्थ
5:19 नौवाँ दृश्य: भगीरथ
6:00 समाधान
6:15 समापन

▶ अगला एपिसोड: E35 गंगा की दो आपत्तियाँ
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #भगीरथ #भागवतपुराण #Bhagiratha #गंगावतरण #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (293/500)
```
अंशुमान और दिलीप: गंगा लाने में असफल दो राजा, Anshuman and Dilipa: 2 Kings Who Failed to Bring Ganga, भगीरथ, Bhagiratha, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E35 गंगा की दो आपत्तियाँ
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
एक राजा ने… जीवन भर तप किया। एक ही लक्ष्य के लिए। 🔱 अंशुमान और दिलीप: गंगा लाने में असफल दो राजा
पूरी कथा: सूर्यवंश कथा · एपिसोड 34 (Related video में लिंक)
#Shorts #सूर्यवंश #भगीरथ #पौराणिककथा
```

### E35 · गंगा की दो आपत्तियाँ

*Ganga's 2 Objections to Coming Down* · भगीरथ, भाग 2/8 · थंबनेल पर: **कौन थामेगा?** (English: WHO CATCHES HER?)

**YouTube title** (35/100)
```
गंगा की दो आपत्तियाँ | सूर्यवंश कथा
```
**YouTube description**
```
गंगा प्रकट हुईं। राजा भगीरथ के सामने।
भगीरथ ने कहा… "माँ, पृथ्वी पर चलिए।"
और गंगा ने कहा… "पहले मेरे दो प्रश्नों का उत्तर दो।"
पहला प्रश्न सब जानते हैं।

सूर्यवंश कथा · एपिसोड 35 / 84 · भगीरथ (भाग 2 / 8)
In this episode: Ganga's force, the sins of the world, and Bhagiratha's two answers.

📜 स्रोत: श्रीमद्भागवत 9.9 (भगीरथ का तप, गंगा की दो आपत्तियाँ और उत्तर, शिव का तप)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:19 कथा का द्वार
0:46 पहला दृश्य: तीसरी पीढ़ी का तप
1:16 दूसरा दृश्य: गंगा प्रकट हुईं
1:48 तीसरा दृश्य: पहली आपत्ति
2:21 चौथा दृश्य: पहला उत्तर
2:54 पाँचवाँ दृश्य: दूसरी आपत्ति
3:37 छठा दृश्य: दूसरा उत्तर
4:17 सातवाँ दृश्य: एक चक्र
4:55 आठवाँ दृश्य: शिव का तप
5:35 नौवाँ दृश्य: "भगीरथ प्रयत्न"
6:01 समाधान
6:12 समापन

▶ अगला एपिसोड: E36 गंगा कहाँ से आती हैं: विष्णु के चरण से शिव की जटा तक
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #भगीरथ #भागवतपुराण #Bhagiratha #गंगावतरण #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (250/500)
```
गंगा की दो आपत्तियाँ, Ganga's 2 Objections to Coming Down, भगीरथ, Bhagiratha, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E36 गंगा कहाँ से आती हैं: विष्णु के चरण से शिव की जटा तक
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
गंगा प्रकट हुईं। राजा भगीरथ के सामने। 🔱 गंगा की दो आपत्तियाँ
पूरी कथा: सूर्यवंश कथा · एपिसोड 35 (Related video में लिंक)
#Shorts #सूर्यवंश #भगीरथ #पौराणिककथा
```

### E36 · गंगा कहाँ से आती हैं: विष्णु के चरण से शिव की जटा तक

*Where Ganga Comes From: Vishnu's Foot to Shiva's Hair* · भगीरथ, भाग 3/8 · थंबनेल पर: **हिमालय से पहले** (English: BEFORE THE HIMALAYA)

**YouTube title** (67/100)
```
गंगा कहाँ से आती हैं: विष्णु के चरण से शिव की जटा तक | सूर्यवंश कथा
```
**YouTube description**
```
भागवत कहता है… गंगा हिमालय से नहीं निकलतीं।
वे निकलती हैं… ब्रह्मांड के बाहर से।
एक चरण ने… पूरे ब्रह्मांड की दीवार भेद दी। और उस छेद से… जो जल भीतर आया… वही गंगा है।

सूर्यवंश कथा · एपिसोड 36 / 84 · भगीरथ (भाग 3 / 8)
In this episode: The Bhagavata's account of Ganga's source, and Shiva holding her.

📜 स्रोत: श्रीमद्भागवत 5.17 (गंगा का उद्गम और मार्ग) · 8.20-21 (वामन-त्रिविक्रम) · वाल्मीकि रामायण, बाल कांड (शिव की जटा में गंगा)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:18 कथा का द्वार
0:44 पहला दृश्य: तीन पग
1:22 दूसरा दृश्य: ब्रह्मांड की दीवार
1:56 तीसरा दृश्य: ध्रुव और सप्तर्षि
2:36 चौथा दृश्य: चार धाराएँ
3:10 पाँचवाँ दृश्य: भागवत और भगीरथ
3:51 छठा दृश्य: जटाओं में गिरीं
4:33 सातवाँ दृश्य: भगीरथ का फिर तप
5:06 आठवाँ दृश्य: सात धाराएँ
5:41 नौवाँ दृश्य: गंगाधर
6:11 समाधान
6:31 समापन

▶ अगला एपिसोड: E37 जह्नु ने गंगा को पी लिया
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #भगीरथ #भागवतपुराण #Bhagiratha #गंगावतरण #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (300/500)
```
गंगा कहाँ से आती हैं: विष्णु के चरण से शिव की जटा तक, Where Ganga Comes From: Vishnu's Foot to Shiva's Hair, भगीरथ, Bhagiratha, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E37 जह्नु ने गंगा को पी लिया
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
भागवत कहता है… गंगा हिमालय से नहीं निकलतीं। 🔱 गंगा कहाँ से आती हैं: विष्णु के चरण से शिव की जटा तक
पूरी कथा: सूर्यवंश कथा · एपिसोड 36 (Related video में लिंक)
#Shorts #सूर्यवंश #भगीरथ #पौराणिककथा
```

### E37 · जह्नु ने गंगा को पी लिया

*Jahnu Drank the Ganga: The Detour Bhagiratha Didn't Plan* · भगीरथ, भाग 4/8 · थंबनेल पर: **निगल ली** (English: SWALLOWED)

**YouTube title** (39/100)
```
जह्नु ने गंगा को पी लिया | सूर्यवंश कथा
```
**YouTube description**
```
गंगा… जिन्हें स्वर्ग से उतारने में तीन पीढ़ियाँ लगीं।
जिन्हें शिव की जटाएँ भी वर्षों तक रोके रहीं।
उन्हें एक ऋषि ने… एक ही घूँट में… पी लिया।
और भगीरथ… खाली नदी के तट पर खड़े रह गए।

सूर्यवंश कथा · एपिसोड 37 / 84 · भगीरथ (भाग 4 / 8)
In this episode: The sage who drank the river, and why she is Jahnavi.

📜 स्रोत: वाल्मीकि रामायण, बाल कांड (जह्नु और गंगा) · श्रीमद्भागवत 9.15 (जह्नु का गंगा-पान और वंश) · परंपरा (सुल्तानगंज)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:19 कथा का द्वार
0:44 पहला दृश्य: रथ के पीछे नदी
1:26 दूसरा दृश्य: एक यज्ञशाला
1:57 तीसरा दृश्य: ऋषि का क्रोध
2:36 चौथा दृश्य: भगीरथ, फिर अकेले
3:11 पाँचवाँ दृश्य: विनती
3:56 छठा दृश्य: कानों से निकलीं
4:26 सातवाँ दृश्य: भागवत में जह्नु
5:13 आठवाँ दृश्य: विश्वामित्र ने राम को सुनाई
5:55 नौवाँ दृश्य: उत्तरवाहिनी गंगा
6:35 समाधान
6:52 समापन

▶ अगला एपिसोड: E38 वह दिन जब साठ हज़ार पूर्वज मुक्त हुए
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #भगीरथ #भागवतपुराण #Bhagiratha #गंगावतरण #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (275/500)
```
जह्नु ने गंगा को पी लिया, Jahnu Drank the Ganga: The Detour Bhagiratha Didn't Plan, भगीरथ, Bhagiratha, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E38 वह दिन जब साठ हज़ार पूर्वज मुक्त हुए
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
गंगा… जिन्हें स्वर्ग से उतारने में तीन पीढ़ियाँ लगीं। 🔱 जह्नु ने गंगा को पी लिया
पूरी कथा: सूर्यवंश कथा · एपिसोड 37 (Related video में लिंक)
#Shorts #सूर्यवंश #भगीरथ #पौराणिककथा
```

### E38 · वह दिन जब साठ हज़ार पूर्वज मुक्त हुए

*The Day 60,000 Ancestors Were Freed* · भगीरथ, भाग 5/8 · थंबनेल पर: **राख ने छुआ** (English: ASHES TOUCHED)

**YouTube title** (51/100)
```
वह दिन जब साठ हज़ार पूर्वज मुक्त हुए | सूर्यवंश कथा
```
**YouTube description**
```
राख का एक ढेर।
साठ हज़ार राजकुमारों की।
वह वर्षों से वहाँ पड़ा था। पीढ़ियों से। एक दादा चले गए। एक पिता चले गए। और राख… प्रतीक्षा करती रही।
और फिर… एक दिन… एक बूँद… उस पर गिरी।

सूर्यवंश कथा · एपिसोड 38 / 84 · भगीरथ (भाग 5 / 8)
In this episode: Ganga following Bhagiratha's chariot to the ashes, and the name Bhagirathi.

📜 स्रोत: श्रीमद्भागवत 9.9 (राख का स्पर्श और मुक्ति) · वाल्मीकि रामायण, बाल कांड (ब्रह्मा का वचन) · भूगोल और परंपरा (गंगोत्री, गौमुख, देवप्रयाग)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:21 कथा का द्वार
0:48 पहला दृश्य: पाताल का द्वार
1:24 दूसरा दृश्य: गंगा उतरीं
1:37 तीसरा दृश्य: स्पर्श
2:07 चौथा दृश्य: भागवत का तर्क
2:48 पाँचवाँ दृश्य: सगर, अंशुमान, दिलीप
3:32 छठा दृश्य: ब्रह्मा का वचन
3:58 सातवाँ दृश्य: भागीरथी
4:24 आठवाँ दृश्य: आज की भागीरथी
5:09 नौवाँ दृश्य: भगीरथ का अंत
5:35 दसवाँ दृश्य: अस्थि-विसर्जन
6:31 समाधान
6:49 समापन

▶ अगला एपिसोड: E39 ऋतुपर्ण: वह पासे का उस्ताद जिसने नल की सहायता की
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #भगीरथ #भागवतपुराण #Bhagiratha #गंगावतरण #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (266/500)
```
वह दिन जब साठ हज़ार पूर्वज मुक्त हुए, The Day 60,000 Ancestors Were Freed, भगीरथ, Bhagiratha, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E39 ऋतुपर्ण: वह पासे का उस्ताद जिसने नल की सहायता की
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
राख का एक ढेर। 🔱 वह दिन जब साठ हज़ार पूर्वज मुक्त हुए
पूरी कथा: सूर्यवंश कथा · एपिसोड 38 (Related video में लिंक)
#Shorts #सूर्यवंश #भगीरथ #पौराणिककथा
```

### E39 · ऋतुपर्ण: वह पासे का उस्ताद जिसने नल की सहायता की

*Rituparna: The Dice-Master Who Helped Nala* · भगीरथ, भाग 6/8 · थंबनेल पर: **नल का मित्र** (English: NALA'S FRIEND)

**YouTube title** (63/100)
```
ऋतुपर्ण: वह पासे का उस्ताद जिसने नल की सहायता की | सूर्यवंश कथा
```
**YouTube description**
```
एक राजा ने… दौड़ते रथ से… एक पेड़ को देखा।
और बिना गिने बता दिया… "इस पेड़ पर इतने पत्ते हैं… इतने फल।"
उसका सारथी रथ रोककर नीचे उतरा। और गिनने लगा।
संख्या… बिल्कुल सही थी।

सूर्यवंश कथा · एपिसोड 39 / 84 · भगीरथ (भाग 6 / 8)
In this episode: Bhagiratha's descendant and his part in the Nala-Damayanti story.

📜 स्रोत: श्रीमद्भागवत 9.9 (भगीरथ के बाद का वंश और ऋतुपर्ण) · महाभारत, वन पर्व (नलोपाख्यान)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:26 कथा का द्वार
0:50 पहला दृश्य: भगीरथ के बाद
1:29 दूसरा दृश्य: नल कौन थे?
2:04 तीसरा दृश्य: पासे का खेल
2:47 चौथा दृश्य: बाहुक
3:31 पाँचवाँ दृश्य: ऋतुपर्ण का सारथी
4:03 छठा दृश्य: एक दिन में सौ योजन
4:41 सातवाँ दृश्य: पेड़ के पत्ते
5:17 आठवाँ दृश्य: कलि निकला
5:57 नौवाँ दृश्य: दमयंती ने पहचाना
6:30 समाधान
6:51 समापन

▶ अगला एपिसोड: E40 सौदास: वह सूर्यवंशी राजा जो नरभक्षी बना
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #भगीरथ #भागवतपुराण #Bhagiratha #गंगावतरण #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (285/500)
```
ऋतुपर्ण: वह पासे का उस्ताद जिसने नल की सहायता की, Rituparna: The Dice-Master Who Helped Nala, भगीरथ, Bhagiratha, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E40 सौदास: वह सूर्यवंशी राजा जो नरभक्षी बना
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
एक राजा ने… दौड़ते रथ से… एक पेड़ को देखा। 🔱 ऋतुपर्ण: वह पासे का उस्ताद जिसने नल की सहायता की
पूरी कथा: सूर्यवंश कथा · एपिसोड 39 (Related video में लिंक)
#Shorts #सूर्यवंश #भगीरथ #पौराणिककथा
```

### E40 · सौदास: वह सूर्यवंशी राजा जो नरभक्षी बना

*Saudasa: The Sun King Cursed to Eat Humans* · भगीरथ, भाग 7/8 · थंबनेल पर: **चितकबरे पैर** (English: SPOTTED FEET)

**YouTube title** (54/100)
```
सौदास: वह सूर्यवंशी राजा जो नरभक्षी बना | सूर्यवंश कथा
```
**YouTube description**
```
एक राजा… अपने गुरु को शाप देने वाला था। हाथ में जल। मुँह में मंत्र।
उसकी पत्नी ने उसका हाथ पकड़ लिया।
और वह जल… किसी और पर नहीं… उसके अपने पैरों पर गिरा।
और उसके पैर… हमेशा के लिए… चितकबरे हो गए।

सूर्यवंश कथा · एपिसोड 40 / 84 · भगीरथ (भाग 7 / 8)
In this episode: The disguised cook, Vasishtha's curse, and the name Kalmashapada.

📜 स्रोत: श्रीमद्भागवत 9.9 (सौदास, कल्माषपाद, अश्मक) · महाभारत, आदि पर्व (शक्ति और पराशर से संबंध)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:20 कथा का द्वार
0:45 पहला दृश्य: शिकार में एक राक्षस
1:22 दूसरा दृश्य: रसोइया
1:42 तीसरा दृश्य: वसिष्ठ का शाप
2:10 चौथा दृश्य: बारह वर्ष
2:53 पाँचवाँ दृश्य: राजा का जल
3:39 छठा दृश्य: राक्षस राजा
4:10 सातवाँ दृश्य: दूसरा शाप
4:43 आठवाँ दृश्य: बारह वर्ष बाद
5:04 नौवाँ दृश्य: अश्मक
5:35 महाभारत की एक परछाईं
6:00 समाधान
6:22 समापन

▶ अगला एपिसोड: E41 खट्वांग: जीने के लिए 48 मिनट
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #भगीरथ #भागवतपुराण #Bhagiratha #गंगावतरण #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (276/500)
```
सौदास: वह सूर्यवंशी राजा जो नरभक्षी बना, Saudasa: The Sun King Cursed to Eat Humans, भगीरथ, Bhagiratha, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E41 खट्वांग: जीने के लिए 48 मिनट
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
एक राजा… अपने गुरु को शाप देने वाला था। हाथ में जल। मुँह में मंत्र। 🔱 सौदास: वह सूर्यवंशी राजा जो नरभक्षी बना
पूरी कथा: सूर्यवंश कथा · एपिसोड 40 (Related video में लिंक)
#Shorts #सूर्यवंश #भगीरथ #पौराणिककथा
```

### E41 · खट्वांग: जीने के लिए 48 मिनट

*Khatvanga: 48 Minutes to Live* · भगीरथ, भाग 8/8 · थंबनेल पर: **एक मुहूर्त** (English: ONE MUHURTA)

**YouTube title** (43/100)
```
खट्वांग: जीने के लिए 48 मिनट | सूर्यवंश कथा
```
**YouTube description**
```
देवताओं ने एक राजा से कहा… "वर माँगो।"
राजा ने पूछा… "पहले यह बताइए… मेरे पास जीवन कितना बचा है?"
देवताओं ने कहा… "एक मुहूर्त।"
यानी… अड़तालीस मिनट।

सूर्यवंश कथा · एपिसोड 41 / 84 · भगीरथ (भाग 8 / 8)
In this episode: Mulaka hidden by women from Parashurama, and the king who used his last muhurta.

📜 स्रोत: श्रीमद्भागवत 9.9 (मूलक "नारीकवच" और खट्वांग) · 2.1 (शुकदेव द्वारा परीक्षित को खट्वांग का उदाहरण)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:16 कथा का द्वार
0:46 पहला दृश्य: नारी-कवच
1:34 दूसरा दृश्य: मूलक से खट्वांग तक
1:56 तीसरा दृश्य: देवताओं का युद्ध
2:23 चौथा दृश्य: "मेरे पास कितना समय है?"
3:07 पाँचवाँ दृश्य: एक मुहूर्त
3:32 छठा दृश्य: विमान से घर
3:52 सातवाँ दृश्य: खट्वांग के विचार
4:45 आठवाँ दृश्य: मुक्ति
5:08 नौवाँ दृश्य: परीक्षित के सात दिन
6:10 दसवाँ दृश्य: शुभ मुहूर्त
6:58 समाधान
7:20 समापन

▶ अगला एपिसोड: E42 रघु कौन थे? भागवत उन्हें एक पंक्ति देता है
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #भगीरथ #भागवतपुराण #Bhagiratha #गंगावतरण #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (252/500)
```
खट्वांग: जीने के लिए 48 मिनट, Khatvanga: 48 Minutes to Live, भगीरथ, Bhagiratha, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E42 रघु कौन थे? भागवत उन्हें एक पंक्ति देता है
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
देवताओं ने एक राजा से कहा… "वर माँगो।" 🔱 खट्वांग: जीने के लिए 48 मिनट
पूरी कथा: सूर्यवंश कथा · एपिसोड 41 (Related video में लिंक)
#Shorts #सूर्यवंश #भगीरथ #पौराणिककथा
```

### E42 · रघु कौन थे? भागवत उन्हें एक पंक्ति देता है

*Who Was Raghu? The Bhagavata Gives Him 1 Line* · राजा रघु, भाग 1/5 · थंबनेल पर: **एक श्लोक** (English: ONE VERSE)

**YouTube title** (57/100)
```
रघु कौन थे? भागवत उन्हें एक पंक्ति देता है | सूर्यवंश कथा
```
**YouTube description**
```
श्रीराम को हम क्या-क्या कहते हैं?
राघव। रघुनंदन। रघुपति। रघुवीर। रघुकुल-तिलक।
हर नाम… एक राजा की ओर इशारा करता है… रघु।
और भागवत… इस राजा को कितना स्थान देता है?

सूर्यवंश कथा · एपिसोड 42 / 84 · राजा रघु (भाग 1 / 5)
In this episode: The single line, and why three texts give Raghu three different fathers.

📜 स्रोत: श्रीमद्भागवत 9.10 (पहला श्लोक) · कालिदास, रघुवंश (सर्ग 1) · वाल्मीकि रामायण, बाल कांड (वंशावली) · तुलसीदास, रामचरितमानस
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:23 कथा का द्वार
0:52 पहला दृश्य: भागवत की पंक्ति
1:27 दूसरा दृश्य: एक छोटा-सा प्रश्न
1:57 तीसरा दृश्य: भागवत इतना कम क्यों?
2:32 चौथा दृश्य: कालिदास का रघुवंश
3:11 पाँचवाँ दृश्य: कालिदास की विनम्रता
3:45 छठा दृश्य: तीन वंशावलियाँ
4:26 सातवाँ दृश्य: इसका क्या अर्थ है?
5:03 आठवाँ दृश्य: रघुकुल रीति
5:46 नौवाँ दृश्य: एक नाम का भार
6:16 समाधान
6:31 समापन

▶ अगला एपिसोड: E43 दिलीप और नंदिनी: वह गाय जिसने रघु दिया
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #रघुवंश #भागवतपुराण #Raghuvansh #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (280/500)
```
रघु कौन थे? भागवत उन्हें एक पंक्ति देता है, Who Was Raghu? The Bhagavata Gives Him 1 Line, राजा रघु, Raghu, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E43 दिलीप और नंदिनी: वह गाय जिसने रघु दिया
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
श्रीराम को हम क्या-क्या कहते हैं? 🔱 रघु कौन थे? भागवत उन्हें एक पंक्ति देता है
पूरी कथा: सूर्यवंश कथा · एपिसोड 42 (Related video में लिंक)
#Shorts #सूर्यवंश #रघुवंश #पौराणिककथा
```

### E43 · दिलीप और नंदिनी: वह गाय जिसने रघु दिया

*Dilipa and Nandini: The Cow That Gave Raghu* · राजा रघु, भाग 2/5 · थंबनेल पर: **सिंह की परीक्षा** (English: THE LION'S TEST)

**YouTube title** (53/100)
```
दिलीप और नंदिनी: वह गाय जिसने रघु दिया | सूर्यवंश कथा
```
**YouTube description**
```
एक सिंह… एक गाय पर झपटा।
राजा ने तीर निकालना चाहा। पर उसका हाथ… जम गया। तरकश पर चिपक गया।
तब राजा ने… सिंह से कहा…
"इस गाय को छोड़ दो। इसकी जगह… मुझे खा लो।"

सूर्यवंश कथा · एपिसोड 43 / 84 · राजा रघु (भाग 2 / 5)
In this episode: Raghu's father in Kalidasa, serving the cow Nandini, and the lion.

📜 स्रोत: कालिदास, रघुवंश (सर्ग 1-3) · यह कथा भागवत में नहीं है
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:18 कथा का द्वार
0:44 पहला दृश्य: आदर्श राजा, अधूरा घर
1:24 दूसरा दृश्य: वसिष्ठ के आश्रम
1:46 तीसरा दृश्य: एक भूल
2:29 चौथा दृश्य: नंदिनी की सेवा
3:08 पाँचवाँ दृश्य: सिंह
3:39 छठा दृश्य: "मुझे खा लो"
4:23 सातवाँ दृश्य: परीक्षा
4:50 आठवाँ दृश्य: रघु का जन्म
5:25 नौवाँ दृश्य: सेवा से जन्मा
6:06 समाधान
6:20 समापन

▶ अगला एपिसोड: E44 युवा रघु ने इंद्र से युद्ध किया
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #रघुवंश #भागवतपुराण #Raghuvansh #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (274/500)
```
दिलीप और नंदिनी: वह गाय जिसने रघु दिया, Dilipa and Nandini: The Cow That Gave Raghu, राजा रघु, Raghu, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E44 युवा रघु ने इंद्र से युद्ध किया
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
एक सिंह… एक गाय पर झपटा। 🔱 दिलीप और नंदिनी: वह गाय जिसने रघु दिया
पूरी कथा: सूर्यवंश कथा · एपिसोड 43 (Related video में लिंक)
#Shorts #सूर्यवंश #रघुवंश #पौराणिककथा
```

### E44 · युवा रघु ने इंद्र से युद्ध किया

*Young Raghu Fought Indra Over a Horse* · राजा रघु, भाग 3/5 · थंबनेल पर: **वह झुका नहीं** (English: HE DIDN'T BACK DOWN)

**YouTube title** (46/100)
```
युवा रघु ने इंद्र से युद्ध किया | सूर्यवंश कथा
```
**YouTube description**
```
एक युवा राजकुमार… देवताओं के राजा इंद्र के सामने खड़ा था।
इंद्र के हाथ में वज्र। राजकुमार के हाथ में… केवल एक धनुष।
इंद्र ने वज्र चलाया। राजकुमार गिरा।
और फिर… उठ खड़ा हुआ।

सूर्यवंश कथा · एपिसोड 44 / 84 · राजा रघु (भाग 3 / 5)
In this episode: Raghu guarding his father's horse sacrifice.

📜 स्रोत: कालिदास, रघुवंश (सर्ग 3) · संदर्भ: श्रीमद्भागवत 4.19, 9.8 (इंद्र द्वारा घोड़े की चोरी)
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:19 कथा का द्वार
0:41 पहला दृश्य: निन्यानवे यज्ञ
1:13 दूसरा दृश्य: रक्षक रघु
1:38 तीसरा दृश्य: अदृश्य चोर
2:09 चौथा दृश्य: इंद्र को ललकार
2:45 पाँचवाँ दृश्य: इंद्र का उत्तर
3:20 छठा दृश्य: युद्ध
3:54 सातवाँ दृश्य: उठ खड़े हुए
4:28 आठवाँ दृश्य: एक वर
5:01 नौवाँ दृश्य: पिता का आलिंगन
5:34 दसवाँ दृश्य: इंद्र और यह वंश
6:34 समाधान
6:48 समापन

▶ अगला एपिसोड: E45 रघु की चारों दिशाओं में विजय
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #रघुवंश #भागवतपुराण #Raghuvansh #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (261/500)
```
युवा रघु ने इंद्र से युद्ध किया, Young Raghu Fought Indra Over a Horse, राजा रघु, Raghu, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E45 रघु की चारों दिशाओं में विजय
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
एक युवा राजकुमार… देवताओं के राजा इंद्र के सामने खड़ा था। 🔱 युवा रघु ने इंद्र से युद्ध किया
पूरी कथा: सूर्यवंश कथा · एपिसोड 44 (Related video में लिंक)
#Shorts #सूर्यवंश #रघुवंश #पौराणिककथा
```

### E45 · रघु की चारों दिशाओं में विजय

*Raghu's Conquest of 4 Directions* · राजा रघु, भाग 4/5 · थंबनेल पर: **उत्तर से दक्षिण** (English: NORTH TO SOUTH)

**YouTube title** (43/100)
```
रघु की चारों दिशाओं में विजय | सूर्यवंश कथा
```
**YouTube description**
```
एक राजा… अपनी सेना लेकर निकला।
पूर्व में… समुद्र तक। दक्षिण में… मलय पर्वत तक। पश्चिम में… फ़ारस तक। उत्तर में… हिमालय के पार तक।
और जब लौटा… तो उसने जो किया… वह इस विजय से भी बड़ा था।

सूर्यवंश कथा · एपिसोड 45 / 84 · राजा रघु (भाग 4 / 5)
In this episode: The digvijaya, region by region.

📜 स्रोत: कालिदास, रघुवंश (सर्ग 4) · यह कथा भागवत में नहीं है
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:21 कथा का द्वार
0:48 पहला दृश्य: शरद ऋतु
1:23 दूसरा दृश्य: पूर्व दिशा
2:01 तीसरा दृश्य: दक्षिण दिशा
2:43 चौथा दृश्य: पश्चिम दिशा
3:20 पाँचवाँ दृश्य: उत्तर दिशा
3:55 छठा दृश्य: हिमालय
4:20 सातवाँ दृश्य: कामरूप
4:57 आठवाँ दृश्य: धर्म-विजय
5:34 नौवाँ दृश्य: एक चित्र, एक युग का
6:10 समाधान
6:27 समापन

▶ अगला एपिसोड: E46 रघु ने सब दान कर दिया। फिर कौत्स आए।
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #रघुवंश #भागवतपुराण #Raghuvansh #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (253/500)
```
रघु की चारों दिशाओं में विजय, Raghu's Conquest of 4 Directions, राजा रघु, Raghu, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E46 रघु ने सब दान कर दिया। फिर कौत्स आए।
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
एक राजा… अपनी सेना लेकर निकला। 🔱 रघु की चारों दिशाओं में विजय
पूरी कथा: सूर्यवंश कथा · एपिसोड 45 (Related video में लिंक)
#Shorts #सूर्यवंश #रघुवंश #पौराणिककथा
```

### E46 · रघु ने सब दान कर दिया। फिर कौत्स आए।

*Raghu Gave Away All He Owned. Then Kautsa Arrived.* · राजा रघु, भाग 5/5 · थंबनेल पर: **मिट्टी के बर्तन** (English: CLAY PLATES)

**YouTube title** (51/100)
```
रघु ने सब दान कर दिया। फिर कौत्स आए। | सूर्यवंश कथा
```
**YouTube description**
```
एक युवा विद्यार्थी… चारों दिशाओं के विजेता… सम्राट रघु के पास आया।
उसे अपने गुरु को चौदह करोड़ स्वर्ण मुद्राएँ देनी थीं।
पर जब वह महल पहुँचा… तो सम्राट ने उसका स्वागत… मिट्टी के बर्तन में जल देकर किया।
और विद्यार्थी समझ गया… यहाँ कुछ नहीं बचा।

सूर्यवंश कथा · एपिसोड 46 / 84 · राजा रघु (भाग 5 / 5)
In this episode: The Vishvajit sacrifice, the student's fee, and the gold from Kubera.

📜 स्रोत: कालिदास, रघुवंश (सर्ग 4 का अंत और सर्ग 5) · यह कथा भागवत में नहीं है
हर कथा के स्रोत स्क्रीन पर दिखाए गए हैं। जहाँ कथा लोक-परंपरा या बाद के ग्रंथों से है, वहाँ भी बताया गया है।

⏱ अध्याय
0:00 हुक
0:23 कथा का द्वार
0:44 पहला दृश्य: विश्वजित यज्ञ
1:29 दूसरा दृश्य: मिट्टी के बर्तन
1:54 तीसरा दृश्य: कौत्स
2:45 चौथा दृश्य: कौत्स का संकोच
3:16 पाँचवाँ दृश्य: "रुको"
3:52 छठा दृश्य: कुबेर पर आक्रमण
4:25 सातवाँ दृश्य: सोने की वर्षा
4:54 आठवाँ दृश्य: "सब ले जाओ"
5:31 नौवाँ दृश्य: आशीर्वाद
6:00 समाधान
6:26 समापन

▶ अगला एपिसोड: E47 अज की यात्रा: वह हाथी जो गंधर्व था
▶ पूरी शृंखला (प्लेलिस्ट): [link]

वाचन: AI आवाज़ (ElevenLabs) · चित्र: AI से बनाए गए (Google) · पटकथा: स्रोत-ग्रंथों पर आधारित
Narration: AI voice (ElevenLabs) · Illustrations: AI-generated (Google) · Script: written from the cited texts

#सूर्यवंश #रघुवंश #भागवतपुराण #Raghuvansh #Suryavansh #हिंदूपौराणिककथा #IndianMythology #BhagavataPurana #पौराणिककथा #सनातनधर्म #HindiKahani #Mythology
```
**YouTube tags field** (279/500)
```
रघु ने सब दान कर दिया। फिर कौत्स आए।, Raghu Gave Away All He Owned. Then Kautsa Arrived., राजा रघु, Raghu, सूर्यवंश, Suryavansh, सूर्यवंश कथा, भागवत पुराण, Bhagavata Purana, Srimad Bhagavatam, हिंदू पौराणिक कथा, Hindu mythology, Ikshvaku dynasty, रामायण, Hindi story, पौराणिक कथा
```
**YouTube pinned comment**
```
आपके अनुसार, इस कथा में सबसे कठिन निर्णय किसका था? 👇
अगला एपिसोड: E47 अज की यात्रा: वह हाथी जो गंधर्व था
```
**YouTube Short** (optional: 30-60 s vertical clip of the hook, linked to the full episode)
```
एक युवा विद्यार्थी… चारों दिशाओं के विजेता… सम्राट रघु के पास आया। 🔱 रघु ने सब दान कर दिया। फिर कौत्स आए।
पूरी कथा: सूर्यवंश कथा · एपिसोड 46 (Related video में लिंक)
#Shorts #सूर्यवंश #रघुवंश #पौराणिककथा
```
