"""
Complete A1 and A2 graded books with Indonesian translations per paragraph.
Grammar progression:
- A1: Present Simple, simple sentences (5-9 words), NO direct speech, basic can/can't, 70-95 words/chapter.
- A2: Simple Past + Future (will/going to), direct speech ("..."), because/so/when/after,
      modals (can/could/must/should), First Conditional, 170-240 words/chapter.
"""

A1_A2_BOOKS = [
    {
        "id": "a1-folk-tales",
        "title": "Simple Classic Folk Tales (Complete 6 Tales)",
        "author": "Traditional / Brothers Grimm",
        "cefr": "A1",
        "toeflIbt": "< 20",
        "toeflItp": "< 337",
        "estimatedPages": 30,
        "estimatedTime": "1 - 1.5 hours",
        "coverColor": "emerald",
        "isUnabridged": False,
        "description": "Six complete classic folk tales in simple A1 English (Present Simple, no direct speech) with Indonesian translation.",
        "chapters": [
            {
                "id": "ch-1",
                "title": "1. The Three Little Pigs",
                "paragraphs": [
                    "Three little pigs leave home. They want to build houses.",
                    "The first pig builds a house of straw. It is fast and easy.",
                    "The second pig builds a house of sticks. It is a little stronger.",
                    "The third pig works hard. He builds a house of bricks.",
                    "Soon, a big bad wolf comes. He blows down the straw house. He blows down the stick house.",
                    "The two pigs run to the brick house. The wolf blows hard, but the brick house stands strong. The three pigs are safe!"
                ],
                "translationsId": [
                    "Tiga babi kecil meninggalkan rumah. Mereka ingin membangun rumah sendiri.",
                    "Babi pertama membangun rumah dari jerami. Pekerjaan itu cepat dan mudah.",
                    "Babi kedua membangun rumah dari ranting kayu. Rumah itu sedikit lebih kuat.",
                    "Babi ketiga bekerja keras. Ia membangun rumah dari batu bata.",
                    "Segera datang seekor serigala besar yang jahat. Ia meniup roboh rumah jerami. Ia juga meniup roboh rumah ranting.",
                    "Kedua babi itu berlari ke rumah batu bata. Serigala meniup dengan keras, tetapi rumah batu bata tetap berdiri kokoh. Ketiga babi itu selamat!"
                ]
            },
            {
                "id": "ch-2",
                "title": "2. Little Red Riding Hood",
                "paragraphs": [
                    "A little girl wears a red coat. People call her Little Red Riding Hood.",
                    "One day, she takes food to her sick grandmother. Her mother tells her to stay on the path.",
                    "In the forest, she meets a wolf. She tells the wolf about her grandmother and the small house.",
                    "The wolf runs ahead. He hides inside the warm bed.",
                    "Soon, the girl arrives and sees big eyes and big teeth. She shouts for help. A woodcutter hears her and saves them both."
                ],
                "translationsId": [
                    "Seorang gadis kecil memakai mantel merah. Orang-orang memanggilnya Si Kerudung Merah.",
                    "Suatu hari, ia membawa makanan untuk neneknya yang sakit. Ibunya memintanya tetap berada di jalan setapak.",
                    "Di hutan, ia bertemu seekor serigala. Ia bercerita kepada serigala tentang neneknya dan rumah kecil itu.",
                    "Serigala berlari lebih dulu. Ia bersembunyi di dalam tempat tidur yang hangat.",
                    "Segera gadis itu tiba dan melihat mata besar serta gigi besar. Ia berteriak meminta tolong. Seorang penebang kayu mendengarnya dan menyelamatkan mereka berdua."
                ]
            },
            {
                "id": "ch-3",
                "title": "3. Goldilocks and the Three Bears",
                "paragraphs": [
                    "Three bears live in a small house in the woods. They go for a walk before breakfast.",
                    "A girl named Goldilocks finds the house. She walks inside.",
                    "She eats the little bear's soup. It is warm and good.",
                    "She sits on the little chair, and it breaks. Then she sleeps in the little bed.",
                    "The three bears come home. Goldilocks wakes up, feels scared, and runs back home."
                ],
                "translationsId": [
                    "Tiga beruang tinggal di sebuah rumah kecil di hutan. Mereka pergi berjalan-jalan sebelum sarapan.",
                    "Seorang gadis bernama Goldilocks menemukan rumah itu. Ia masuk ke dalam.",
                    "Ia memakan sup milik beruang kecil. Sup itu hangat dan enak.",
                    "Ia duduk di kursi kecil, dan kursi itu patah. Lalu ia tidur di tempat tidur kecil.",
                    "Ketiga beruang pulang ke rumah. Goldilocks terbangun, merasa takut, lalu berlari pulang."
                ]
            },
            {
                "id": "ch-4",
                "title": "4. The Gingerbread Man",
                "paragraphs": [
                    "An old woman bakes a cookie. The cookie looks like a little man.",
                    "Suddenly, the cookie jumps out of the oven! He runs out the door very fast.",
                    "He laughs and runs down the road. Nobody can catch the fast cookie.",
                    "A cow, a horse, and a farmer chase him. They run fast, but he runs faster.",
                    "At a river, a clever fox offers to carry him across. On the fox's nose, snap! The fox eats him."
                ],
                "translationsId": [
                    "Seorang wanita tua memanggang kue. Kue itu tampak seperti manusia kecil.",
                    "Tiba-tiba, kue itu melompat keluar dari oven! Ia berlari keluar pintu dengan sangat cepat.",
                    "Ia tertawa dan berlari menyusuri jalan. Tidak ada yang bisa menangkap kue yang cepat itu.",
                    "Seekor sapi, kuda, dan petani mengejarnya. Mereka berlari cepat, tetapi ia berlari lebih cepat.",
                    "Di tepi sungai, seekor rubah cerdik menawarkan diri menggendongnya menyeberang. Di hidung rubah, hap! Rubah itu memakannya."
                ]
            },
            {
                "id": "ch-5",
                "title": "5. The Little Red Hen",
                "paragraphs": [
                    "A little red hen finds some grains of wheat. She asks her friends for help.",
                    "The cat, the duck, and the dog do not want to work. So the hen plants the wheat herself.",
                    "Later, she cuts the wheat and bakes fresh bread. Nobody helps her.",
                    "Soon, the warm bread smells very good. All her friends come and want to eat it.",
                    "The hen says no. She does all the work, so she eats the bread herself."
                ],
                "translationsId": [
                    "Seekor ayam betina merah kecil menemukan beberapa biji gandum. Ia meminta bantuan teman-temannya.",
                    "Kucing, bebek, dan anjing tidak mau bekerja. Jadi ayam itu menanam gandumnya sendiri.",
                    "Kemudian, ia memotong gandum dan memanggang roti segar. Tidak ada yang membantunya.",
                    "Segera roti hangat itu berbau sangat harum. Semua temannya datang dan ingin memakannya.",
                    "Ayam itu menolak. Ia mengerjakan semua pekerjaan itu, jadi ia memakan roti itu sendiri."
                ]
            },
            {
                "id": "ch-6",
                "title": "6. Jack and the Beanstalk",
                "paragraphs": [
                    "Jack and his mother are very poor. Jack sells their cow for five magic beans.",
                    "His mother is angry and throws the beans outside. The next morning, a giant beanstalk reaches the sky!",
                    "Jack climbs up and finds a giant's castle. He sees a hen that lays golden eggs.",
                    "Jack takes the golden hen and climbs down fast. The angry giant chases him.",
                    "Jack cuts the beanstalk with an axe. The giant falls, and Jack and his mother are never poor again."
                ],
                "translationsId": [
                    "Jack dan ibunya sangat miskin. Jack menjual sapi mereka untuk lima kacang ajaib.",
                    "Ibunya marah dan membuang kacang itu ke luar. Keesokan paginya, pohon kacang raksasa tumbuh menjulang ke langit!",
                    "Jack memanjat ke atas dan menemukan istana raksasa. Ia melihat ayam yang bertelur emas.",
                    "Jack mengambil ayam emas itu dan turun dengan cepat. Raksasa yang marah mengejarnya.",
                    "Jack menebang pohon kacang dengan kapak. Raksasa itu terjatuh, dan Jack beserta ibunya tidak pernah miskin lagi."
                ]
            }
        ]
    },
    {
        "id": "a1-andersen-tales",
        "title": "The Ugly Duckling & Simple Tales (Complete 5 Tales)",
        "author": "Hans Christian Andersen",
        "cefr": "A1",
        "toeflIbt": "< 20",
        "toeflItp": "< 337",
        "estimatedPages": 35,
        "estimatedTime": "1.5 hours",
        "coverColor": "emerald",
        "isUnabridged": False,
        "description": "Five complete Hans Christian Andersen fairy tales in clear A1 English (Present Simple, no direct speech) with Indonesian translation.",
        "chapters": [
            {
                "id": "ch-1",
                "title": "1. The Ugly Duckling",
                "paragraphs": [
                    "A mother duck sits on her eggs. Five small yellow ducklings come out, and one big gray duckling.",
                    "The other birds laugh at the big gray duckling. They call him ugly.",
                    "He feels sad and leaves the farm. He hides near a lake during the cold winter.",
                    "In the spring, he sees white swans on the water. He looks at himself in the lake.",
                    "He is not an ugly duckling anymore. He is a beautiful white swan!"
                ],
                "translationsId": [
                    "Seekor induk bebek mengerami telur-telurnya. Lima anak bebek kuning kecil menetas, dan satu anak bebek abu-abu besar.",
                    "Burung-burung lain menertawakan anak bebek abu-abu besar itu. Mereka menyebutnya jelek.",
                    "Ia merasa sedih dan meninggalkan peternakan. Ia bersembunyi di dekat danau selama musim dingin yang dingin.",
                    "Pada musim semi, ia melihat angsa putih di atas air. Ia melihat bayangannya sendiri di danau.",
                    "Ia bukan lagi anak bebek yang jelek. Ia adalah seekor angsa putih yang indah!"
                ]
            },
            {
                "id": "ch-2",
                "title": "2. The Princess and the Pea",
                "paragraphs": [
                    "A prince wants to marry a real princess. He travels far, but he cannot find one.",
                    "One rainy night, a wet girl knocks on the castle door. She tells them she is a real princess.",
                    "The queen puts one tiny pea under twenty soft mattresses. The girl sleeps on that tall bed.",
                    "In the morning, the girl looks very tired. She feels something hard in her bed all night.",
                    "Only a real princess can feel one tiny pea. The prince is happy and marries her."
                ],
                "translationsId": [
                    "Seorang pangeran ingin menikahi seorang putri sejati. Ia bepergian jauh, tetapi tidak berhasil menemukannya.",
                    "Pada suatu malam hujan, seorang gadis basah kuyup mengetuk pintu istana. Ia memberi tahu mereka bahwa ia adalah putri sejati.",
                    "Sang ratu menaruh satu kacang polong kecil di bawah dua puluh kasur empuk. Gadis itu tidur di tempat tidur tinggi tersebut.",
                    "Di pagi hari, gadis itu tampak sangat lelah. Ia merasakan sesuatu yang keras di tempat tidurnya sepanjang malam.",
                    "Hanya putri sejati yang bisa merasakan satu kacang polong kecil. Sang pangeran gembira dan menikahinya."
                ]
            },
            {
                "id": "ch-3",
                "title": "3. The Emperor's New Clothes",
                "paragraphs": [
                    "An emperor loves new clothes. Two clever men say they can make magic cloth.",
                    "They tell everyone a trick. Only smart people can see the cloth, and foolish people see nothing.",
                    "In truth, the men make no cloth at all. The emperor is afraid to look foolish, so he pretends to see it.",
                    "He walks through the city without real clothes. Everyone claps and stays quiet.",
                    "Then a little child sees the emperor and laughs. Everyone finally tells the truth."
                ],
                "translationsId": [
                    "Seorang kaisar sangat menyukai pakaian baru. Dua pria cerdik berkata mereka bisa membuat kain ajaib.",
                    "Mereka memberi tahu semua orang sebuah tipuan. Hanya orang pintar yang bisa melihat kain itu, dan orang bodoh tidak melihat apa-apa.",
                    "Sebenarnya, kedua pria itu tidak membuat kain sama sekali. Kaisar takut terlihat bodoh, jadi ia berpura-pura melihatnya.",
                    "Ia berjalan keliling kota tanpa pakaian sungguhan. Semua orang bertepuk tangan dan diam saja.",
                    "Lalu seorang anak kecil melihat sang kaisar dan tertawa. Akhirnya semua orang berkata jujur."
                ]
            },
            {
                "id": "ch-4",
                "title": "4. Thumbelina",
                "paragraphs": [
                    "A kind woman plants a magic seed. Inside the flower, she finds a tiny girl no bigger than a thumb.",
                    "She names the tiny girl Thumbelina. Thumbelina sleeps in a small walnut shell.",
                    "One night, a frog takes her away. Thumbelina cries and wants to go home.",
                    "A friendly bird helps her fly to a warm, sunny garden.",
                    "There, Thumbelina meets a tiny king of the flowers, and they live happily together."
                ],
                "translationsId": [
                    "Seorang wanita baik hati menanam biji ajaib. Di dalam bunga, ia menemukan gadis mungil sebesar ibu jari.",
                    "Ia menamai gadis mungil itu Thumbelina. Thumbelina tidur di dalam cangkang kenari kecil.",
                    "Suatu malam, seekor katak membawanya pergi. Thumbelina menangis dan ingin pulang.",
                    "Seekor burung yang ramah membantunya terbang ke taman yang hangat dan cerah.",
                    "Di sana, Thumbelina bertemu raja bunga yang mungil, dan mereka hidup bahagia bersama."
                ]
            },
            {
                "id": "ch-5",
                "title": "5. The Steadfast Tin Soldier",
                "paragraphs": [
                    "A boy gets twenty-five tin soldiers for his birthday. One soldier has only one leg, but he stands straight.",
                    "On the table, he sees a pretty paper dancer. He likes her very much.",
                    "A gust of wind blows the soldier out the window. He falls into a paper boat on the street.",
                    "Water carries the boat down to the sea, and a big fish swallows him.",
                    "Later, the cook finds the soldier inside the fish and brings him back to the boy's room!"
                ],
                "translationsId": [
                    "Seorang anak laki-laki mendapat dua puluh lima prajurit timah untuk ulang tahunnya. Satu prajurit hanya berkaki satu, tetapi ia berdiri tegak.",
                    "Di atas meja, ia melihat penari kertas yang cantik. Ia sangat menyukainya.",
                    "Embusan angin meniup prajurit itu keluar jendela. Ia jatuh ke dalam perahu kertas di jalan.",
                    "Air membawa perahu itu menuju laut, dan seekor ikan besar menelannya.",
                    "Kemudian, koki menemukan prajurit itu di dalam ikan dan membawanya kembali ke kamar anak itu!"
                ]
            }
        ]
    },
    {
        "id": "aesop-fables",
        "title": "Aesop's Fables (Complete 20 Fables)",
        "author": "Aesop",
        "cefr": "A2",
        "toeflIbt": "32 - 41",
        "toeflItp": "380 - 459",
        "estimatedPages": 75,
        "estimatedTime": "3 - 4 hours",
        "coverColor": "emerald",
        "isUnabridged": False,
        "description": "Twenty complete Aesop's fables rewritten in clear, lively A2 English with direct speech and Indonesian translation per paragraph.",
        "chapters": [
            {
                "id": "ch-1",
                "title": "1. The Tortoise and the Hare",
                "paragraphs": [
                    "In a sunny meadow, a fast Hare loved to boast about his speed. Whenever he saw the slow Tortoise, he laughed loudly.",
                    "\"You walk so slowly!\" the Hare said one morning. \"You will never reach the forest before sunset.\"",
                    "The Tortoise smiled calmly and replied, \"I may be slow, but I never give up. If you run a race with me today, I will show you what steady steps can do.\"",
                    "The Hare laughed and agreed, because he was sure of an easy victory. When the Fox shouted, \"Ready, set, go!\" the Hare dashed forward like the wind.",
                    "Soon, the Hare was far ahead. He looked back and could not even see the Tortoise. \"I have plenty of time,\" he said to himself. \"I will take a short nap under this shady tree.\"",
                    "While the Hare slept deeply, the Tortoise walked on step by step without stopping. When the Hare finally woke up, he saw the Tortoise near the finish line.",
                    "\"Wait for me!\" cried the Hare, running as fast as he could. But it was too late. The Tortoise crossed the line first and proved that slow and steady wins the race."
                ],
                "translationsId": [
                    "Di sebuah padang rumput yang cerah, seekor Kelinci cepat suka menyombongkan kecepatannya. Setiap kali melihat Kura-kura yang lambat, ia tertawa keras.",
                    "\"Kamu berjalan sangat lambat!\" kata Kelinci suatu pagi. \"Kamu tidak akan pernah sampai ke hutan sebelum matahari terbenam.\"",
                    "Kura-kura tersenyum tenang dan menjawab, \"Aku memang lambat, tetapi aku tidak pernah menyerah. Jika kamu berlomba lari denganku hari ini, aku akan menunjukkan apa yang bisa dilakukan langkah yang tekun.\"",
                    "Kelinci tertawa dan setuju, karena ia yakin akan menang mudah. Ketika Rubah berteriak, \"Bersiap, mulai!\" Kelinci melesat ke depan seperti angin.",
                    "Segera, Kelinci sudah jauh di depan. Ia menoleh ke belakang dan bahkan tidak bisa melihat Kura-kura. \"Aku punya banyak waktu,\" katanya dalam hati. \"Aku akan tidur siang sebentar di bawah pohon rindang ini.\"",
                    "Sementara Kelinci tertidur lelap, Kura-kura terus berjalan selangkah demi selangkah tanpa berhenti. Ketika Kelinci akhirnya terbangun, ia melihat Kura-kura sudah dekat garis finis.",
                    "\"Tunggu aku!\" seru Kelinci sambil berlari sekuat tenaga. Namun sudah terlambat. Kura-kura melewati garis lebih dulu dan membuktikan bahwa pelan namun pasti memenangkan perlombaan."
                ]
            },
            {
                "id": "ch-2",
                "title": "2. The Fox and the Grapes",
                "paragraphs": [
                    "On a hot summer afternoon, a hungry Fox walked through a quiet vineyard. He had eaten nothing since morning, and his stomach growled.",
                    "Suddenly, he stopped and looked up. High above his head hung a big bunch of dark, juicy grapes on a wooden trellis.",
                    "\"Oh, look at those sweet grapes!\" the Fox said happily. \"They will cool my throat and satisfy my hunger. I must have them!\"",
                    "He stepped back, took a deep breath, and jumped as high as he could. However, his teeth snapped at empty air, because the vine was too high.",
                    "\"I can do better than that,\" he muttered. He ran fast and leaped again, and then a third time, until his legs ached and he fell into the dust.",
                    "After resting for a moment, he looked up at the grapes with angry eyes. He knew he could never reach them.",
                    "So the Fox turned around, lifted his nose, and said, \"Those grapes are probably sour anyway. Why should I waste my time?\" People often pretend to dislike what they cannot get."
                ],
                "translationsId": [
                    "Pada suatu sore musim panas yang terik, seekor Rubah lapar berjalan melewati kebun anggur yang sunyi. Ia belum makan apa pun sejak pagi, dan perutnya berbunyi.",
                    "Tiba-tiba, ia berhenti dan mendongak. Tinggi di atas kepalanya tergantung setangkai besar anggur gelap yang ranum di atas para-para kayu.",
                    "\"Oh, lihat anggur manis itu!\" kata Rubah dengan gembira. \"Anggur itu akan menyegarkan tenggorokanku dan mengenyangkan laparku. Aku harus mendapatkannya!\"",
                    "Ia mundur selangkah, menarik napas dalam, lalu melompat setinggi mungkin. Namun giginya hanya menggigit udara kosong, karena pohon rambat itu terlalu tinggi.",
                    "\"Aku bisa melompat lebih tinggi dari itu,\" gumamnya. Ia berlari cepat dan melompat lagi, lalu ketiga kalinya, hingga kakinya pegal dan ia jatuh ke tanah berdebu.",
                    "Setelah beristirahat sejenak, ia menatap anggur itu dengan mata kesal. Ia sadar tidak akan pernah bisa menjangkaunya.",
                    "Maka Rubah berbalik, mengangkat hidungnya, dan berkata, \"Anggur itu mungkin memang asam. Mengapa aku harus membuang waktuku?\" Orang sering berpura-pura tidak menyukai hal yang tidak bisa mereka dapatkan."
                ]
            },
            {
                "id": "ch-3",
                "title": "3. The Boy Who Cried Wolf",
                "paragraphs": [
                    "A young shepherd boy watched his sheep every day on a green hill near a village. The work was quiet, and soon he felt very bored.",
                    "One afternoon, he decided to play a trick. He ran toward the village and shouted, \"Help! Help! A big wolf is chasing my sheep!\"",
                    "The villagers dropped their tools and ran up the hill to save him. When they arrived, there was no wolf, and the boy laughed loudly.",
                    "\"You must not lie like that!\" an old farmer warned him. \"If you play tricks, nobody will trust you.\" The next day, the boy shouted \"Wolf!\" again, and once more the angry villagers found nothing.",
                    "A few days later, a real gray wolf crept out of the dark forest and attacked the flock. The terrified boy screamed, \"Wolf! Wolf! Please come and help me!\"",
                    "Down in the village, the people heard his cries, but they shook their heads. \"He is only joking again,\" a baker said. \"We will not climb that hill for nothing.\"",
                    "Nobody came to help, and the wolf scattered the sheep. That evening, the boy sat crying because he learned too late that a liar is not believed even when he tells the truth."
                ],
                "translationsId": [
                    "Seorang anak gembala menjaga dombanya setiap hari di bukit hijau dekat desa. Pekerjaan itu sunyi, dan segera ia merasa sangat bosan.",
                    "Suatu sore, ia memutuskan bermain tipuan. Ia berlari ke arah desa dan berteriak, \"Tolong! Tolong! Seekor serigala besar mengejar dombaku!\"",
                    "Warga desa menjatuhkan alat mereka dan berlari mendaki bukit untuk menolongnya. Saat mereka tiba, tidak ada serigala, dan anak itu tertawa keras.",
                    "\"Kamu tidak boleh berbohong seperti itu!\" seorang petani tua memperingatkannya. \"Jika kamu terus menipu, tidak ada yang akan memercayaimu.\" Keesokan harinya, anak itu berteriak \"Serigala!\" lagi, dan sekali lagi warga yang marah tidak menemukan apa-apa.",
                    "Beberapa hari kemudian, serigala abu-abu sungguhan keluar dari hutan gelap dan menyerang kawanan domba. Anak yang ketakutan itu menjerit, \"Serigala! Serigala! Tolong datang dan bantu aku!\"",
                    "Di bawah di desa, orang-orang mendengar teriakannya, tetapi mereka menggelengkan kepala. \"Ia hanya bercanda lagi,\" kata seorang pembuat roti. \"Kita tidak akan mendaki bukit itu dengan sia-sia.\"",
                    "Tidak ada yang datang menolong, dan serigala itu mencerai-beraikan dombanya. Malam itu, anak itu duduk menangis karena ia terlambat belajar bahwa pembohong tidak akan dipercaya bahkan saat berkata jujur."
                ]
            },
            {
                "id": "ch-4",
                "title": "4. The Lion and the Mouse",
                "paragraphs": [
                    "One warm afternoon, a mighty Lion was sleeping peacefully under a shady tree. A tiny Mouse ran across his nose by accident and woke him up.",
                    "The angry Lion caught the little Mouse under his giant paw. \"How dare you wake the king of the forest?\" he roared. \"I am going to eat you right now!\"",
                    "The Mouse trembled in fear and squeaked, \"Oh, please let me go, great Lion! If you spare my life today, I will surely help you someday!\"",
                    "The Lion laughed heartily at the idea. \"How could a tiny creature like you ever help a strong lion?\" he asked. Still, he felt kind and lifted his paw to let her go.",
                    "A few days later, the Lion walked into a hunter's rope net and could not escape. He roared so loudly that the trees shook.",
                    "The little Mouse heard his roar and ran quickly to the spot. \"Do not worry, friend!\" she said. \"I will set you free!\"",
                    "With her sharp little teeth, she chewed through the thick ropes until the Lion stepped out. \"Thank you, little friend,\" the Lion said softly. Even the smallest friend can be a great help."
                ],
                "translationsId": [
                    "Pada suatu sore yang hangat, seekor Singa perkasa sedang tidur nyenyak di bawah pohon rindang. Seekor Tikus kecil tanpa sengaja berlari melintasi hidungnya dan membangunkannya.",
                    "Singa yang marah menangkap Tikus kecil itu di bawah cakarnya yang raksasa. \"Berani sekali kamu membangunkan raja hutan?\" aumnya. \"Aku akan memakanmu sekarang juga!\"",
                    "Tikus gemetar ketakutan dan mencicit, \"Oh, tolong lepaskan aku, Singa yang agung! Jika Tuan mengampuni hidupku hari ini, aku pasti akan menolong Tuan suatu hari nanti!\"",
                    "Singa tertawa terbahak-bahak mendengar gagasan itu. \"Bagaimana mungkin makhluk sekecil dirimu bisa menolong singa yang kuat?\" tanyanya. Meski begitu, ia merasa iba dan mengangkat cakarnya untuk melepaskannya.",
                    "Beberapa hari kemudian, Singa masuk ke dalam jaring tali pemburu dan tidak bisa meloloskan diri. Ia mengaum begitu keras hingga pepohonan bergetar.",
                    "Tikus kecil mendengar aumannya dan segera berlari ke tempat itu. \"Jangan khawatir, Teman!\" katanya. \"Aku akan membebaskanmu!\"",
                    "Dengan gigi kecilnya yang tajam, ia menggigit tali-tali tebal itu hingga Singa bisa keluar. \"Terima kasih, sahabat kecil,\" kata Singa lembut. Teman sekecil apa pun bisa memberi pertolongan besar."
                ]
            },
            {
                "id": "ch-5",
                "title": "5. The Ant and the Grasshopper",
                "paragraphs": [
                    "All summer long, a little Ant worked hard from morning until night. He carried heavy grains of wheat to his underground home.",
                    "Nearby, a cheerful Grasshopper sat on a green leaf and played his violin. He laughed when he saw the Ant sweating in the sun.",
                    "\"Why are you working so hard?\" the Grasshopper asked. \"Come and sing with me! Summer is the time for fun.\"",
                    "The Ant stopped for a second and replied, \"I am saving food for the cold winter. You should store some food too, or you will be hungry later.\"",
                    "\"Winter is far away!\" said the Grasshopper, and he kept singing all day. Soon, however, cold winds blew, snow covered the fields, and no food remained outside.",
                    "Shivering and starving, the Grasshopper knocked on the Ant's door. \"Please, friend Ant, can you give me a little grain to eat?\" he begged.",
                    "The Ant opened the door and shared a small bowl of soup. \"You may eat with me today,\" the Ant said gently, \"but remember: we must work today so we are ready for tomorrow.\""
                ],
                "translationsId": [
                    "Sepanjang musim panas, seekor Semut kecil bekerja keras dari pagi hingga malam. Ia mengangkut butir-butir gandum berat ke rumahnya di bawah tanah.",
                    "Di dekat situ, seekor Belalang yang ceria duduk di atas daun hijau dan memainkan biolanya. Ia tertawa ketika melihat Semut berkeringat di bawah matahari.",
                    "\"Mengapa kamu bekerja sekeras itu?\" tanya Belalang. \"Kemari dan bernyanyilah bersamaku! Musim panas adalah waktu untuk bersenang-senang.\"",
                    "Semut berhenti sejenak dan menjawab, \"Aku sedang menyimpan makanan untuk musim dingin yang dingin. Kamu juga harus menyimpan makanan, atau nanti kamu akan kelaparan.\"",
                    "\"Musim dingin masih jauh!\" kata Belalang, lalu ia terus bernyanyi sepanjang hari. Namun segera angin dingin bertiup, salju menutupi ladang, dan tidak ada makanan tersisa di luar.",
                    "Sambil menggigil dan kelaparan, Belalang mengetuk pintu Semut. \"Tolong, sahabat Semut, bisakah kamu memberiku sedikit biji untuk dimakan?\" pintanya.",
                    "Semut membuka pintu dan berbagi semangkuk kecil sup. \"Kamu boleh makan bersamaku hari ini,\" kata Semut lembut, \"tetapi ingatlah: kita harus bekerja hari ini agar siap menghadapi hari esok.\""
                ]
            },
            {
                "id": "ch-6",
                "title": "6. The Crow and the Pitcher",
                "paragraphs": [
                    "After flying for miles under the hot sun, a thirsty Crow landed in a quiet garden. His throat was dry, and he needed water badly.",
                    "Happily, he spotted a tall clay pitcher near a stone wall. He flew down and looked inside, hoping for a cool drink.",
                    "\"Oh no!\" the Crow sighed. \"There is only a little water at the very bottom. My beak cannot reach it at all!\"",
                    "He tried to push the pitcher over, because he thought the water might pour out, but the clay jar was too heavy for him to move.",
                    "Then the Crow looked around the ground and noticed many small pebbles. Suddenly, a clever idea came into his head.",
                    "\"If I drop these stones into the pitcher, the water will rise!\" he said excitedly. One by one, he picked up pebbles in his beak and dropped them in.",
                    "Slowly, the water rose higher and higher until it reached the top. The Crow drank happily and thought, \"Where there is a will, there is always a way.\""
                ],
                "translationsId": [
                    "Setelah terbang bermil-mil di bawah terik matahari, seekor Gagak yang haus mendarat di sebuah taman yang sunyi. Tenggorokannya kering, dan ia sangat membutuhkan air.",
                    "Dengan gembira, ia melihat sebuah kendi tanah liat tinggi di dekat dinding batu. Ia terbang turun dan menengok ke dalam, berharap mendapat minuman segar.",
                    "\"Oh, tidak!\" keluh Gagak. \"Hanya ada sedikit air di bagian paling dasar. Paruhku sama sekali tidak bisa menjangkaunya!\"",
                    "Ia mencoba mendorong kendi itu agar terguling, karena ia mengira airnya akan mengalir keluar, tetapi kendi tanah liat itu terlalu berat untuk ia gerakkan.",
                    "Lalu Gagak melihat sekeliling tanah dan melihat banyak batu kerikil kecil. Tiba-tiba, sebuah ide cerdik muncul di kepalanya.",
                    "\"Jika aku menjatuhkan batu-batu ini ke dalam kendi, airnya akan naik!\" katanya penuh semangat. Satu per satu, ia mengambil kerikil dengan paruhnya dan menjatuhkannya ke dalam.",
                    "Perlahan-lahan, air naik semakin tinggi hingga mencapai permukaan atas. Gagak minum dengan gembira dan berpikir, \"Di mana ada kemauan, di situ selalu ada jalan.\""
                ]
            },
            {
                "id": "ch-7",
                "title": "7. The Dog and His Shadow",
                "paragraphs": [
                    "One morning, a lucky Dog found a big, juicy bone behind a butcher's shop. He held it tightly in his mouth and hurried toward home.",
                    "To reach his house, he had to cross a narrow wooden bridge over a clear, calm river. The sun shone brightly on the water.",
                    "Halfway across the bridge, the Dog looked down and saw his own reflection in the water. Because he did not understand reflections, he thought it was another dog.",
                    "\"Look at that dog down there!\" he thought to himself. \"His bone looks even bigger and tastier than mine!\"",
                    "Greedy thoughts filled his head. \"If I bark loudly, I will scare him and take his bone too!\" he told himself.",
                    "So the Dog opened his mouth wide and gave a loud \"Woof!\" At that very moment, his own bone slipped out and sank to the bottom of the river.",
                    "He stared at the empty water in sadness. \"I was foolish and greedy,\" he sighed. Now he had no bone at all. Be thankful for what you already have."
                ],
                "translationsId": [
                    "Suatu pagi, seekor Anjing yang beruntung menemukan tulang besar yang lezat di belakang toko daging. Ia menggigitnya erat-erat di mulut dan bergegas pulang.",
                    "Untuk sampai ke rumahnya, ia harus menyeberangi jembatan kayu sempit di atas sungai yang jernih dan tenang. Matahari bersinar cerah di atas air.",
                    "Di tengah jembatan, Anjing itu menunduk dan melihat bayangannya sendiri di air. Karena tidak memahami pantulan, ia mengira itu anjing lain.",
                    "\"Lihat anjing di bawah sana!\" pikirnya dalam hati. \"Tulangnya tampak jauh lebih besar dan lebih lezat daripada milikku!\"",
                    "Pikiran serakah memenuhi kepalanya. \"Jika aku menyalak keras, aku akan menakutinya dan merebut tulangnya juga!\" katanya pada diri sendiri.",
                    "Maka Anjing itu membuka mulutnya lebar-lebar dan menyalak keras, \"Guk!\" Tepat pada saat itu, tulangnya sendiri terlepas dan tenggelam ke dasar sungai.",
                    "Ia menatap air yang kosong dengan sedih. \"Aku bodoh dan serakah,\" keluhnya. Kini ia tidak punya tulang sama sekali. Bersyukurlah atas apa yang sudah kamu miliki."
                ]
            },
            {
                "id": "ch-8",
                "title": "8. The Town Mouse and the Country Mouse",
                "paragraphs": [
                    "A Country Mouse invited his cousin from the city to visit his cozy little home in a quiet field. They ate simple beans, corn, and fresh berries.",
                    "The Town Mouse tasted the food and wrinkled his nose. \"My dear cousin,\" he said, \"how can you live on such plain food? Come with me to the city, and I will show you real luxury!\"",
                    "The Country Mouse felt curious, so he traveled to the city that evening. In a grand house, they found a table covered with sweet cakes, cheese, and fruit.",
                    "\"This is wonderful!\" whispered the Country Mouse happily. \"I have never tasted anything so delicious!\"",
                    "Suddenly, loud barking echoed through the hall, and two huge dogs rushed into the room! The two mice ran in terror and squeezed into a tiny dark hole.",
                    "After waiting in fear for a long time, the Country Mouse packed his small bag. \"Goodbye, cousin,\" he said quietly. \"I am going back to my quiet field.\"",
                    "\"Why are you leaving so soon?\" asked the Town Mouse. His cousin replied, \"A simple meal in peace is much better than a rich feast in fear.\""
                ],
                "translationsId": [
                    "Seekor Tikus Desa mengundang sepupunya dari kota untuk mengunjungi rumah kecilnya yang nyaman di ladang yang tenang. Mereka makan kacang sederhana, jagung, dan buah beri segar.",
                    "Tikus Kota mencicipi makanan itu dan mengerutkan hidungnya. \"Sepupuku tersayang,\" katanya, \"bagaimana kamu bisa hidup dengan makanan sesederhana ini? Ikutlah denganku ke kota, dan aku akan menunjukkan kemewahan sejati!\"",
                    "Tikus Desa merasa penasaran, jadi ia pergi ke kota malam itu. Di sebuah rumah megah, mereka menemukan meja penuh kue manis, keju, dan buah-buahan.",
                    "\"Ini luar biasa!\" bisik Tikus Desa dengan gembira. \"Aku belum pernah mencicipi sesuatu yang selezat ini!\"",
                    "Tiba-tiba, gonggongan keras menggema di aula, dan dua anjing besar berlari masuk ke ruangan! Kedua tikus berlari ketakutan dan berdesakan masuk ke lubang kecil yang gelap.",
                    "Setelah menunggu dalam ketakutan cukup lama, Tikus Desa mengemasi tas kecilnya. \"Selamat tinggal, sepupu,\" katanya pelan. \"Aku akan pulang ke ladangku yang tenang.\"",
                    "\"Mengapa kamu pergi secepat ini?\" tanya Tikus Kota. Sepupunya menjawab, \"Makanan sederhana dalam ketenangan jauh lebih baik daripada pesta mewah dalam ketakutan.\""
                ]
            },
            {
                "id": "ch-9",
                "title": "9. The Goose with the Golden Eggs",
                "paragraphs": [
                    "A poor farmer and his wife lived on a small farm. One morning, they found a shiny yellow egg in their goose's nest.",
                    "\"Look at this!\" the farmer cried in amazement. \"It is heavy, and it shines like real gold!\" When they took it to town, the goldsmith confirmed it was pure gold.",
                    "Every single morning after that, the special goose laid one golden egg. Soon, the farmer and his wife became very rich and bought fine clothes.",
                    "However, the more gold they got, the greedier they became. One night, the farmer said to his wife, \"Why should we wait for just one egg each day?\"",
                    "\"You are right!\" his wife answered. \"There must be a whole treasure of gold inside that goose. If we cut her open, we will get it all at once!\"",
                    "The next morning, the greedy farmer killed the goose and looked inside. To his horror, she was just like any ordinary goose, with no gold inside at all.",
                    "\"What have we done?\" cried the wife in tears. They lost both their goose and their daily golden eggs, learning too late that greed destroys what we already have."
                ],
                "translationsId": [
                    "Seorang petani miskin dan istrinya tinggal di peternakan kecil. Suatu pagi, mereka menemukan sebutir telur kuning berkilau di sarang angsa mereka.",
                    "\"Lihat ini!\" seru petani dengan takjub. \"Telur ini berat, dan berkilau seperti emas asli!\" Saat mereka membawanya ke kota, pandai emas memastikan itu emas murni.",
                    "Setiap pagi setelah itu, angsa istimewa tersebut bertelur satu telur emas. Segera, petani dan istrinya menjadi sangat kaya dan membeli pakaian bagus.",
                    "Namun, semakin banyak emas yang mereka dapat, semakin serakah mereka. Suatu malam, petani berkata kepada istrinya, \"Mengapa kita harus menunggu hanya satu telur setiap hari?\"",
                    "\"Kamu benar!\" jawab istrinya. \"Pasti ada harta karun emas di dalam tubuh angsa itu. Jika kita membelahnya, kita akan mendapat semuanya sekaligus!\"",
                    "Keesokan paginya, petani serakah itu membunuh sang angsa dan melihat ke dalam. Betapa terkejutnya ia, angsa itu sama seperti angsa biasa, tanpa ada emas sama sekali di dalamnya.",
                    "\"Apa yang telah kita lakukan?\" tangis istrinya. Mereka kehilangan angsa sekaligus telur emas harian mereka, terlambat belajar bahwa keserakahan menghancurkan apa yang sudah kita miliki."
                ]
            },
            {
                "id": "ch-10",
                "title": "10. The Wind and the Sun",
                "paragraphs": [
                    "One breezy day, the North Wind and the Sun had a loud argument in the sky. Both claimed to be the strongest power in the world.",
                    "\"Nobody can stand against my icy blasts!\" boasted the North Wind. \"I can blow down tall trees and shake the mountains!\"",
                    "The Sun smiled gently and answered, \"Strength is not always loud. Look down at that traveler walking along the road in his thick coat.\"",
                    "\"Let us have a contest,\" the Sun said. \"Whoever can make the traveler take off his coat will be the winner.\"",
                    "The North Wind went first and blew with all his might. Cold air howled around the traveler, who shivered and said, \"What a freezing storm! I must hold my coat tighter!\" Finally, the tired Wind gave up.",
                    "Then it was the Sun's turn. He stepped out from behind the clouds and shone with warm, golden light across the road.",
                    "Soon, the traveler wiped his forehead and said, \"Ah, it is so warm now!\" He happily took off his heavy coat. Kindness and warmth often achieve more than force."
                ],
                "translationsId": [
                    "Pada suatu hari yang berangin, Angin Utara dan Matahari bertengkar keras di langit. Keduanya mengaku sebagai kekuatan terkuat di dunia.",
                    "\"Tidak ada yang bisa menahan tiupan esku!\" sesumbar Angin Utara. \"Aku bisa menumbangkan pohon tinggi dan mengguncang gunung!\"",
                    "Matahari tersenyum lembut dan menjawab, \"Kekuatan tidak selalu keras. Lihatlah pengembara di bawah sana yang berjalan di jalan dengan mantel tebalnya.\"",
                    "\"Mari kita adakan lomba,\" kata Matahari. \"Siapa pun yang bisa membuat pengembara itu melepas mantelnya akan menjadi pemenang.\"",
                    "Angin Utara mencoba lebih dulu dan bertiup sekuat tenaga. Udara dingin menderu di sekitar pengembara, yang menggigil dan berkata, \"Badai yang sangat dingin! Aku harus merapatkan mantelku!\" Akhirnya Angin yang lelah menyerah.",
                    "Lalu tibalah giliran Matahari. Ia keluar dari balik awan dan bersinar dengan cahaya keemasan yang hangat di sepanjang jalan.",
                    "Segera, pengembara itu menyeka dahinya dan berkata, \"Ah, sekarang sangat hangat!\" Ia pun melepas mantel tebalnya dengan senang hati. Kelembutan dan kehangatan sering lebih berhasil daripada paksaan."
                ]
            },
            {
                "id": "ch-11",
                "title": "11. Belling the Cat",
                "paragraphs": [
                    "In a big old farmhouse, a family of mice lived in constant fear. A large, silent cat hunted them every day and caught many of their friends.",
                    "Finally, the mice held a secret meeting in the barn to solve their problem. Everyone sat in a circle and thought hard.",
                    "\"We must do something soon!\" said a mother mouse. \"We cannot even go to the kitchen for a crumb of cheese.\"",
                    "Then a clever young mouse stood up proudly. \"I have a wonderful plan!\" he announced. \"We should tie a small bell around the cat's neck.\"",
                    "\"Why a bell?\" asked several mice. The young mouse smiled and explained, \"When the cat walks, the bell will ring, so we will always hear him coming and hide in time!\"",
                    "All the mice cheered loudly and clapped their paws. They thought the plan was brilliant—until a wise old mouse stood up slowly.",
                    "\"That is a fine idea,\" the old mouse said calmly, \"but tell me one thing: who among us will put the bell on the cat?\" Nobody answered, because good plans are easy to make, but brave action is hard."
                ],
                "translationsId": [
                    "Di sebuah rumah pertanian tua yang besar, sekeluarga tikus hidup dalam ketakutan terus-menerus. Seekor kucing besar yang senyap memburu mereka setiap hari dan menangkap banyak teman mereka.",
                    "Akhirnya, para tikus mengadakan rapat rahasia di lumbung untuk memecahkan masalah mereka. Semua duduk melingkar dan berpikir keras.",
                    "\"Kita harus segera melakukan sesuatu!\" kata seekor induk tikus. \"Kita bahkan tidak bisa pergi ke dapur untuk mengambil remah keju.\"",
                    "Lalu seekor tikus muda yang cerdik berdiri dengan bangga. \"Aku punya rencana hebat!\" ujarnya. \"Kita harus mengikatkan lonceng kecil di leher kucing itu.\"",
                    "\"Mengapa lonceng?\" tanya beberapa tikus. Tikus muda itu tersenyum dan menjelaskan, \"Saat kucing berjalan, loncengnya akan berbunyi, jadi kita selalu mendengar kedatangannya dan bisa bersembunyi tepat waktu!\"",
                    "Semua tikus bersorak keras dan bertepuk tangan. Mereka mengira rencana itu cemerlang—sampai seekor tikus tua yang bijak berdiri perlahan.",
                    "\"Itu ide yang bagus,\" kata tikus tua dengan tenang, \"tetapi jawablah satu hal: siapa di antara kita yang mau memasang lonceng di leher kucing itu?\" Tak ada yang menjawab, karena rencana bagus mudah dibuat, tetapi tindakan berani sulit dilakukan."
                ]
            },
            {
                "id": "ch-12",
                "title": "12. The Fox and the Crow",
                "paragraphs": [
                    "One sunny morning, a black Crow found a large piece of yellow cheese on a windowsill. She flew up to a high tree branch to enjoy her treat.",
                    "A hungry Fox walked under the tree and smelled the delicious cheese. He looked up and quickly thought of a clever trick.",
                    "\"Good morning, beautiful Crow!\" the Fox called out with a big smile. \"How shiny your dark feathers are today!\"",
                    "The Crow felt proud, because nobody had ever praised her like that, but she kept her beak tightly closed around the cheese.",
                    "The Fox stepped closer and continued, \"I am sure your voice is even sweeter than your feathers! If you sing just one song, everyone will call you the queen of all birds!\"",
                    "Hearing this sweet praise, the foolish Crow forgot to be careful. \"Caw! Caw!\" she sang loudly—and at once, the cheese fell straight into the waiting Fox's mouth.",
                    "The Fox swallowed the cheese and laughed, \"Thank you for the cheese, my friend! Next time, do not trust false praise!\""
                ],
                "translationsId": [
                    "Suatu pagi yang cerah, seekor Gagak hitam menemukan sepotong besar keju kuning di ambang jendela. Ia terbang ke dahan pohon tinggi untuk menikmati makanannya.",
                    "Seekor Rubah lapar berjalan di bawah pohon dan mencium bau keju yang lezat. Ia mendongak dan segera memikirkan tipuan yang cerdik.",
                    "\"Selamat pagi, Gagak yang cantik!\" seru Rubah sambil tersenyum lebar. \"Betapa berkilaunya bulu hitammu hari ini!\"",
                    "Gagak merasa bangga, karena belum pernah ada yang memujinya seperti itu, tetapi ia tetap menutup paruhnya rapat-rapat menggigit keju.",
                    "Rubah melangkah lebih dekat dan melanjutkan, \"Aku yakin suaramu jauh lebih merdu daripada bulumu! Jika kamu menyanyikan satu lagu saja, semua akan memanggilmu ratu segala burung!\"",
                    "Mendengar pujian manis itu, Gagak yang bodoh lupa berhati-hati. \"Kaok! Kaok!\" ia bernyanyi keras—dan seketika, keju itu jatuh tepat ke dalam mulut Rubah yang menunggu.",
                    "Rubah menelan keju itu dan tertawa, \"Terima kasih kejunya, Teman! Lain kali, jangan mudah percaya pada pujian palsu!\""
                ]
            },
            {
                "id": "ch-13",
                "title": "13. The Milkmaid and Her Pail",
                "paragraphs": [
                    "A young milkmaid named Patty balanced a full pail of fresh milk on her head as she walked along the country road to the market.",
                    "The morning air was cool, and Patty felt cheerful. As she walked, she began to daydream aloud about her bright future.",
                    "\"First, I will sell this rich milk at the market,\" she said to herself. \"Then, with the money I earn, I will buy thirty fine eggs from the farmer!\"",
                    "She smiled and kept walking. \"When those eggs hatch, I will have thirty plump chickens! I will sell the chickens and buy a lovely green dress and a matching hat!\"",
                    "Patty imagined walking through the village in her new dress while everyone stared in admiration. \"All the girls will ask me where I bought it, and I will just toss my head like this!\"",
                    "Forgot about the pail on her head, Patty tossed her hair proudly. Immediately, the pail tipped over, and white milk splashed across the dusty road.",
                    "Patty looked at the spilled milk and cried, \"Oh, how foolish I was!\" She learned never to count her chickens before they hatch."
                ],
                "translationsId": [
                    "Seorang gadis pemerah susu bernama Patty menyeimbangkan seember penuh susu segar di atas kepalanya saat berjalan di jalan desa menuju pasar.",
                    "Udara pagi terasa sejuk, dan Patty merasa gembira. Sambil berjalan, ia mulai melamun dengan suara keras tentang masa depannya yang cerah.",
                    "\"Pertama, aku akan menjual susu kental ini di pasar,\" katanya pada diri sendiri. \"Lalu, dengan uang yang kudapat, aku akan membeli tiga puluh butir telur bagus dari petani!\"",
                    "Ia tersenyum dan terus berjalan. \"Saat telur-telur itu menetas, aku akan punya tiga puluh ayam gemuk! Aku akan menjual ayam-ayam itu dan membeli gaun hijau cantik serta topi yang serasi!\"",
                    "Patty membayangkan berjalan melewati desa dengan gaun barunya sementara semua orang memandang kagum. \"Semua gadis akan bertanya di mana aku membelinya, dan aku hanya akan mengibaskan kepalaku seperti ini!\"",
                    "Lupa akan ember di kepalanya, Patty mengibaskan rambutnya dengan bangga. Seketika, ember itu miring dan jatuh, dan susu putih tumpah membasahi jalan berdebu.",
                    "Patty memandangi susu yang tumpah dan menangis, \"Oh, betapa bodohnya aku!\" Ia belajar untuk tidak pernah menghitung hasil sebelum benar-benar terjadi."
                ]
            },
            {
                "id": "ch-14",
                "title": "14. The Bundle of Sticks",
                "paragraphs": [
                    "An old father had three strong sons, but they argued and fought from morning until night. Their constant quarrels made their father very sad.",
                    "One evening, the father called his sons into the room. On the table lay a tight bundle of thin wooden sticks tied together with a rope.",
                    "\"My sons,\" the father said softly, \"I want to test your strength. Whoever can break this bundle of sticks in half will win a prize.\"",
                    "The oldest son picked up the bundle and pulled with all his might, but it did not even bend. \"It is impossible!\" he grunted and passed it on.",
                    "The second and third sons tried just as hard, but neither of them could break the bundle. Finally, the father untied the rope and handed each son one single stick.",
                    "\"Now try to break them,\" the father said. Snap, snap, snap! Each son broke his single stick easily in one second.",
                    "The father smiled and told them, \"You are just like these sticks. If you stay united, nobody can hurt you. If you stay divided, you will break easily.\""
                ],
                "translationsId": [
                    "Seorang ayah tua memiliki tiga anak laki-laki yang kuat, tetapi mereka bertengkar dan berkelahi dari pagi hingga malam. Pertengkaran mereka yang terus-menerus membuat ayah mereka sangat sedih.",
                    "Suatu malam, sang ayah memanggil anak-anaknya ke dalam ruangan. Di atas meja tergeletak seikat erat ranting kayu tipis yang diikat dengan tali.",
                    "\"Anak-anakku,\" kata sang ayah lembut, \"aku ingin menguji kekuatan kalian. Siapa pun yang bisa mematahkan ikatan ranting ini menjadi dua akan mendapat hadiah.\"",
                    "Anak sulung mengambil ikatan itu dan menarik sekuat tenaga, tetapi ikatan itu bahkan tidak melengkung. \"Mustahil!\" gerutunya lalu memberikannya kepada adiknya.",
                    "Anak kedua dan ketiga mencoba sama kerasnya, tetapi tak satu pun bisa mematahkan ikatan itu. Akhirnya, sang ayah melepas tali ikatan dan memberi masing-masing satu ranting.",
                    "\"Sekarang cobalah patahkan,\" kata sang ayah. Krek, krek, krek! Setiap anak mematahkan satu rantingnya dengan mudah dalam sedetik.",
                    "Sang ayah tersenyum dan berkata kepada mereka, \"Kalian persis seperti ranting-ranting ini. Jika kalian tetap bersatu, tidak ada yang bisa menyakiti kalian. Jika kalian terpecah belah, kalian akan mudah patah.\""
                ]
            },
            {
                "id": "ch-15",
                "title": "15. The Wolf in Sheep's Clothing",
                "paragraphs": [
                    "A hungry Wolf watched a flock of fat sheep in a green pasture, but the shepherd and his dogs guarded them closely every day.",
                    "One afternoon, the Wolf found an old white sheepskin lying behind a bush. A sly smile appeared on his face.",
                    "\"This is my lucky day!\" the Wolf whispered. \"If I wear this sheepskin, the shepherd will think I am one of his sheep!\"",
                    "He pulled the woolly skin over his back and walked calmly into the middle of the flock. Because he looked like a sheep, neither the shepherd nor the lambs noticed him.",
                    "\"Soon it will be dark,\" the Wolf thought happily, \"and I will enjoy a fine dinner!\" When evening came, the shepherd locked all the sheep inside a wooden pen.",
                    "Later that night, the shepherd needed meat for his family's supper. He walked into the dark pen with a lantern and grabbed the biggest sheep he could see.",
                    "\"Wait—I am not a sheep!\" the Wolf tried to cry, but it was too late. The shepherd caught the Wolf in his own disguise. Evil plans often backfire on the planner."
                ],
                "translationsId": [
                    "Seekor Serigala lapar mengawasi kawanan domba gemuk di padang rumput hijau, tetapi penggembala dan anjing-anjingnya menjaga mereka dengan ketat setiap hari.",
                    "Suatu sore, Serigala menemukan kulit domba putih tua tergeletak di balik semak. Senyum licik muncul di wajahnya.",
                    "\"Ini hari keberuntunganku!\" bisik Serigala. \"Jika aku memakai kulit domba ini, penggembala akan mengira aku salah satu dombanya!\"",
                    "Ia mengenakan kulit berbulu itu di punggungnya dan berjalan tenang ke tengah kawanan. Karena tampak seperti domba, baik penggembala maupun anak-anak domba tidak menyadarinya.",
                    "\"Sebentar lagi hari akan gelap,\" pikir Serigala gembira, \"dan aku akan menikmati makan malam yang lezat!\" Saat malam tiba, penggembala mengunci semua domba di dalam kandang kayu.",
                    "Larut malam itu, penggembala membutuhkan daging untuk makan malam keluarganya. Ia masuk ke kandang gelap membawa lentera dan menangkap domba terbesar yang bisa ia lihat.",
                    "\"Tunggu—aku bukan domba!\" Serigala mencoba berteriak, tetapi sudah terlambat. Penggembala menangkap Serigala dalam penyamarannya sendiri. Rencana jahat sering berbalik mencelakakan pelakunya."
                ]
            },
            {
                "id": "ch-16",
                "title": "16. The Fox and the Stork",
                "paragraphs": [
                    "A sly Fox decided to play a mean trick on his neighbor, the Stork. He invited her to his house for a special dinner.",
                    "\"Welcome, dear Stork!\" said the Fox cheerfully. \"Please sit down and enjoy this delicious hot soup!\"",
                    "However, the Fox served the soup in two very flat, shallow dishes. With his wide tongue, the Fox lapped up his soup in seconds, while the Stork with her long, thin beak could not drink a single drop.",
                    "\"Is something wrong?\" the Fox asked with a fake smile. \"I am afraid I am not very hungry,\" the Stork replied politely, though she felt very angry inside.",
                    "The next day, the Stork invited the Fox to her home. \"Come and share dinner with me!\" she said kindly. When the Fox arrived, he smelled wonderful fish soup.",
                    "To his surprise, the soup was served in two tall, narrow glass jars. The Stork dipped her long beak straight in and drank happily, while the Fox could only lick the rim.",
                    "Hungry and embarrassed, the Fox walked home. \"You played a trick on me first,\" the Stork called after him. Treat others the way you want to be treated."
                ],
                "translationsId": [
                    "Seekor Rubah licik memutuskan mempermainkan tetangganya, sang Bangau. Ia mengundangnya ke rumah untuk makan malam istimewa.",
                    "\"Selamat datang, Bangau tersayang!\" kata Rubah riang. \"Silakan duduk dan nikmati sup panas yang lezat ini!\"",
                    "Namun, Rubah menyajikan sup itu di dua piring yang sangat datar dan dangkal. Dengan lidahnya yang lebar, Rubah menjilati supnya dalam hitungan detik, sementara Bangau yang berparuh panjang dan tipis tidak bisa minum setetes pun.",
                    "\"Apakah ada yang salah?\" tanya Rubah dengan senyum palsu. \"Sepertinya aku sedang tidak terlalu lapar,\" jawab Bangau sopan, meski dalam hati ia sangat marah.",
                    "Keesokan harinya, Bangau mengundang Rubah ke rumahnya. \"Datanglah dan makan malam bersamaku!\" katanya ramah. Saat Rubah tiba, ia mencium aroma sup ikan yang luar biasa.",
                    "Betapa terkejutnya ia, sup itu disajikan dalam dua kendi kaca yang tinggi dan sempit. Bangau mencelupkan paruh panjangnya langsung ke dalam dan minum dengan gembira, sementara Rubah hanya bisa menjilat bibir kendi.",
                    "Dengan perut lapar dan rasa malu, Rubah berjalan pulang. \"Kamu yang mempermainkanku lebih dulu,\" seru Bangau dari belakangnya. Perlakukan orang lain sebagaimana kamu ingin diperlakukan."
                ]
            },
            {
                "id": "ch-17",
                "title": "17. The Frogs Who Wanted a King",
                "paragraphs": [
                    "In a wide, peaceful pond, a community of frogs lived freely with nothing to fear. However, they grew tired of their quiet life.",
                    "\"We need a ruler!\" croaked the frogs together. They looked up to the sky and prayed, \"Oh, great Jupiter, please send us a king!\"",
                    "Jupiter laughed at their foolish wish and threw a huge wooden log into the pond. Splash! The frogs dived under the water in fright.",
                    "After a few minutes, one brave frog poked his head up and saw the log floating quietly. \"He does not move!\" the frog shouted. Soon, all the frogs jumped onto the log and danced on it.",
                    "\"We do not want a silent log!\" they cried to the sky. \"Give us a strong, active king!\"",
                    "This time, Jupiter grew annoyed and sent a big, hungry stork to rule the pond. The stork stepped into the water and began catching and eating the frogs one by one!",
                    "\"Help! Save us!\" the frogs cried, hiding under the lily pads. They learned too late to be grateful for peace and freedom."
                ],
                "translationsId": [
                    "Di sebuah kolam yang luas dan damai, sekumpulan katak hidup bebas tanpa ada yang perlu ditakutkan. Namun, mereka merasa bosan dengan kehidupan yang tenang itu.",
                    "\"Kita butuh seorang penguasa!\" koak para katak bersama-sama. Mereka menengadah ke langit dan berdoa, \"Oh, Jupiter yang agung, tolong kirimkan kami seorang raja!\"",
                    "Jupiter menertawakan keinginan bodoh mereka dan melemparkan sebatang kayu besar ke dalam kolam. Byur! Para katak menyelam ke bawah air karena ketakutan.",
                    "Setelah beberapa menit, satu katak pemberani menyembulkan kepalanya dan melihat kayu itu mengapung tenang. \"Ia tidak bergerak!\" teriak katak itu. Segera, semua katak melompat ke atas kayu dan menari di atasnya.",
                    "\"Kami tidak mau kayu yang diam!\" seru mereka ke langit. \"Berilah kami raja yang kuat dan aktif!\"",
                    "Kali ini, Jupiter merasa kesal dan mengirim seekor bangau besar yang lapar untuk memerintah kolam itu. Bangau itu melangkah ke air dan mulai menangkap serta memakan katak satu per satu!",
                    "\"Tolong! Selamatkan kami!\" teriak para katak sambil bersembunyi di bawah daun teratai. Mereka terlambat belajar untuk mensyukuri kedamaian dan kebebasan."
                ]
            },
            {
                "id": "ch-18",
                "title": "18. The Bear and the Two Travelers",
                "paragraphs": [
                    "Two friends were walking together along a lonely forest path. \"Do not worry,\" said the taller man. \"If danger comes, we will protect each other!\"",
                    "Suddenly, a huge brown Bear stepped out from behind the trees and growled loudly. Both men froze in terror.",
                    "Without saying a word, the taller friend ran to a nearby tree and climbed quickly into the high branches. He left his companion alone on the path below.",
                    "The second traveler had no time to climb, so he threw himself flat on the ground and held his breath. He remembered that bears rarely touch dead bodies.",
                    "The Bear walked over, sniffed around the man's face and ears, and then slowly wandered back into the woods.",
                    "When the Bear was gone, the friend climbed down from the tree and laughed nervously. \"That was close!\" he said. \"I saw the Bear put his mouth near your ear. What did he whisper to you?\"",
                    "The second traveler stood up, brushed off his coat, and replied coldly, \"He told me never to travel with a friend who leaves me behind in danger.\""
                ],
                "translationsId": [
                    "Dua sahabat sedang berjalan bersama menyusuri jalan setapak hutan yang sepi. \"Jangan khawatir,\" kata pria yang lebih tinggi. \"Jika bahaya datang, kita akan saling melindungi!\"",
                    "Tiba-tiba, seekor Beruang cokelat besar keluar dari balik pepohonan dan menggeram keras. Kedua pria itu membeku ketakutan.",
                    "Tanpa berkata sepatah kata pun, teman yang lebih tinggi berlari ke pohon terdekat dan memanjat cepat ke dahan yang tinggi. Ia meninggalkan rekannya sendirian di jalan di bawah.",
                    "Pengembara kedua tidak punya waktu untuk memanjat, jadi ia menjatuhkan diri telungkup di tanah dan menahan napas. Ia ingat bahwa beruang jarang menyentuh tubuh yang sudah mati.",
                    "Beruang itu berjalan mendekat, mengendus sekitar wajah dan telinga pria itu, lalu perlahan berjalan kembali ke dalam hutan.",
                    "Saat Beruang sudah pergi, temannya turun dari pohon dan tertawa gugup. \"Nyaris saja!\" katanya. \"Aku melihat Beruang mendekatkan mulutnya ke telingamu. Apa yang ia bisikkan kepadamu?\"",
                    "Pengembara kedua berdiri, membersihkan mantelnya, dan menjawab dingin, \"Ia berpesan agar aku tidak pernah bepergian dengan teman yang meninggalkanku saat bahaya datang.\""
                ]
            },
            {
                "id": "ch-19",
                "title": "19. The Peacock and Juno",
                "paragraphs": [
                    "A proud Peacock walked through a royal garden, spreading his colorful tail feathers in the sunlight. Everyone admired his beauty, yet he felt unhappy.",
                    "One evening, he heard a little nightingale singing sweetly in the dark branches. When the Peacock tried to sing, only a harsh, ugly squawk came out.",
                    "Feeling jealous, the Peacock went to the goddess Juno. \"Oh, Juno,\" he complained, \"why did you give me such a terrible voice? Even the plain nightingale sings better than I do!\"",
                    "Juno looked at the Peacock kindly and replied, \"My dear bird, you are already the most splendid of all birds. Your neck shines like emerald, and your tail glows like a rainbow.\"",
                    "\"But I want to sing!\" cried the Peacock. \"Everyone stops to listen to the nightingale.\"",
                    "Juno shook her head gently. \"Every creature has its own special gift,\" she said. \"The eagle has strength, the nightingale has song, and you have unmatched beauty.\"",
                    "The Peacock bowed his head and understood. From that day on, he stopped envying others and learned to be happy with his own strengths."
                ],
                "translationsId": [
                    "Seekor Merak yang bangga berjalan di taman kerajaan, membentangkan bulu ekornya yang berwarna-warni di bawah sinar matahari. Semua orang mengagumi keindahannya, namun ia merasa tidak bahagia.",
                    "Suatu malam, ia mendengar burung bulbul kecil bernyanyi merdu di dahan yang gelap. Ketika Merak mencoba bernyanyi, yang keluar hanya suara serak yang jelek.",
                    "Merasa iri, Merak pergi menemui dewi Juno. \"Oh, Juno,\" keluhnya, \"mengapa Engkau memberiku suara seburuk ini? Bahkan burung bulbul yang biasa saja bernyanyi lebih merdu dariku!\"",
                    "Juno memandang Merak dengan ramah dan menjawab, \"Burungku tersayang, kamu sudah menjadi yang paling megah di antara semua burung. Lehermu berkilau seperti zamrud, dan ekormu bersinar seperti pelangi.\"",
                    "\"Tetapi aku ingin bernyanyi!\" seru Merak. \"Semua orang berhenti untuk mendengarkan burung bulbul.\"",
                    "Juno menggelengkan kepala dengan lembut. \"Setiap makhluk memiliki keistimewaan masing-masing,\" katanya. \"Elang memiliki kekuatan, bulbul memiliki nyanyian, dan kamu memiliki keindahan yang tak tertandingi.\"",
                    "Merak menundukkan kepala dan mengerti. Sejak hari itu, ia berhenti iri kepada orang lain dan belajar berbahagia dengan kelebihannya sendiri."
                ]
            },
            {
                "id": "ch-20",
                "title": "20. The Donkey in the Lion's Skin",
                "paragraphs": [
                    "One day, a Donkey wandered into the woods and found a hunter's lion skin lying on the grass. He had a funny idea and pulled the skin over his back.",
                    "\"Now I look just like the king of beasts!\" the Donkey said proudly. He walked back toward the meadow to test his new costume.",
                    "When the sheep, goats, and deer saw him coming, they screamed in panic and ran away. \"Run! A lion is coming!\" they shouted.",
                    "The Donkey felt delighted by their fear. Soon, he met a clever Fox sitting near a bush. Wanting to frighten the Fox too, the Donkey opened his mouth to roar like a lion.",
                    "However, he could only make a loud, silly \"Hee-haw! Hee-haw!\" sound. His long ears also poked out from under the lion's mane.",
                    "The Fox stopped running and burst out laughing. \"Haha!\" he cried. \"I might have been afraid of you too, if I had not heard your voice!\"",
                    "Soon the farmer heard the braying, pulled off the skin, and chased the Donkey back to work. Fine clothes may fool people for a moment, but foolishness reveals itself when it speaks."
                ],
                "translationsId": [
                    "Suatu hari, seekor Keledai berjalan ke hutan dan menemukan kulit singa milik pemburu tergeletak di rumput. Ia mendapat ide lucu dan mengenakan kulit itu di punggungnya.",
                    "\"Sekarang aku tampak persis seperti raja segala binatang!\" kata Keledai bangga. Ia berjalan kembali ke padang rumput untuk menguji kostum barunya.",
                    "Ketika domba, kambing, dan rusa melihatnya datang, mereka menjerit panik dan berlari menjauh. \"Lari! Ada singa datang!\" teriak mereka.",
                    "Keledai merasa senang melihat ketakutan mereka. Segera, ia bertemu seekor Rubah cerdik yang duduk di dekat semak. Karena ingin menakuti Rubah juga, Keledai membuka mulutnya untuk mengaum seperti singa.",
                    "Namun, ia hanya bisa mengeluarkan suara konyol yang keras, \"Ngik-ngok! Ngik-ngok!\" Telinganya yang panjang juga menyembul dari balik surai singa.",
                    "Rubah berhenti berlari dan tertawa terbahak-bahak. \"Haha!\" serunya. \"Aku mungkin ikut takut padamu, seandainya aku tidak mendengar suaramu!\"",
                    "Segera petani mendengar ringkikan itu, melepas kulit singa tersebut, dan menggiring Keledai kembali bekerja. Pakaian bagus mungkin menipu sesaat, tetapi kebodohan akan terlihat saat berbicara."
                ]
            }
        ]
    },
    {
        "id": "a2-peter-rabbit",
        "title": "The Tale of Peter Rabbit & Friends (Complete 4 Stories)",
        "author": "Beatrix Potter",
        "cefr": "A2",
        "toeflIbt": "32 - 41",
        "toeflItp": "380 - 459",
        "estimatedPages": 50,
        "estimatedTime": "2 - 2.5 hours",
        "coverColor": "emerald",
        "isUnabridged": False,
        "description": "Four complete classic stories by Beatrix Potter in lively A2 English with direct speech and Indonesian translation per paragraph.",
        "chapters": [
            {
                "id": "ch-1",
                "title": "1. The Tale of Peter Rabbit",
                "paragraphs": [
                    "Once upon a time, four little rabbits lived with their mother in a cozy sand-bank under the roots of a very big fir tree. Their names were Flopsy, Mopsy, Cotton-tail, and Peter.",
                    "One morning, Mrs. Rabbit put on her bonnet and took her basket. \"Now, my dears,\" she said, \"you may go into the fields or down the lane, but you must not go into Mr. McGregor's garden! Your father had an accident there.\"",
                    "\"Yes, Mother,\" said Flopsy, Mopsy, and Cotton-tail, who were good little bunnies. They walked down the lane to pick sweet blackberries.",
                    "But naughty Peter ran straight to Mr. McGregor's garden and squeezed under the wooden gate! First he ate some fresh lettuce, then crunchy beans, and then red radishes.",
                    "Suddenly, around the corner of the cucumber frame, Peter met Mr. McGregor! The angry farmer jumped up, waved his rake, and shouted, \"Stop, thief!\"",
                    "Peter was terribly frightened and rushed all over the garden because he forgot the way back to the gate. He lost one shoe among the cabbages, lost the other among the potatoes, and caught his blue jacket in a gooseberry net.",
                    "At last, Peter slipped out of his jacket, found the gate, and ran safely home without stopping. That evening, while his sisters ate bread, milk, and blackberries, Peter drank chamomile tea and went straight to bed."
                ],
                "translationsId": [
                    "Pada zaman dahulu, empat kelinci kecil tinggal bersama ibu mereka di tanggul pasir yang nyaman di bawah akar pohon cemara yang sangat besar. Nama mereka adalah Flopsy, Mopsy, Cotton-tail, dan Peter.",
                    "Suatu pagi, Ibu Kelinci memakai topinya dan mengambil keranjangnya. \"Nah, anak-anakku,\" katanya, \"kalian boleh pergi ke ladang atau menyusuri jalan setapak, tetapi kalian tidak boleh masuk ke kebun Tuan McGregor! Ayah kalian pernah celaka di sana.\"",
                    "\"Baik, Ibu,\" kata Flopsy, Mopsy, dan Cotton-tail, yang merupakan kelinci-kelinci baik. Mereka berjalan menyusuri jalan setapak untuk memetik buah beri hitam yang manis.",
                    "Namun Peter yang nakal berlari langsung ke kebun Tuan McGregor dan menyelinap di bawah pagar kayu! Mula-mula ia makan selada segar, lalu kacang renyah, dan kemudian lobak merah.",
                    "Tiba-tiba, di tikungan bedengan mentimun, Peter bertemu Tuan McGregor! Petani yang marah itu melompat berdiri, mengayunkan garunya, dan berteriak, \"Berhenti, pencuri!\"",
                    "Peter sangat ketakutan dan berlarian ke seluruh kebun karena lupa jalan kembali ke gerbang. Sebelah sepatunya hilang di antara kubis, sebelah lagi di antara kentang, dan jaket birunya tersangkut jaring buah beri.",
                    "Akhirnya, Peter melepaskan jaketnya, menemukan gerbang, dan berlari pulang dengan selamat tanpa berhenti. Malam itu, sementara saudara-saudarinya makan roti, susu, dan buah beri, Peter minum teh kamomil dan langsung tidur."
                ]
            },
            {
                "id": "ch-2",
                "title": "2. The Tale of Benjamin Bunny",
                "paragraphs": [
                    "One sunny morning, little Benjamin Bunny sat on a bank and saw Mr. and Mrs. McGregor drive away in their horse cart. He hurried to visit his cousin Peter Rabbit.",
                    "He found Peter sitting in the woods wrapped in a red handkerchief. \"Why do you look so sad, Peter?\" Benjamin asked. \"I lost my blue jacket and shoes in Mr. McGregor's garden,\" Peter whispered.",
                    "\"Cheer up!\" said Benjamin brightly. \"Mr. McGregor is out for the day! If we go back right now, we will easily get your clothes!\"",
                    "Together, they climbed onto the garden wall and dropped down into the soft soil. Soon they saw Peter's little blue jacket and shoes hanging on a tall scarecrow.",
                    "\"Look, there they are!\" cried Benjamin. After Peter put on his clothes, Benjamin picked some onions to take home as a gift for Peter's mother.",
                    "Just as they turned to leave, a big cat walked around the corner! The two frightened rabbits quickly hid under a large basket, and the cat sat right on top of it for five long hours.",
                    "\"We are trapped!\" Peter whispered in tears. At sunset, Old Mr. Bunny came looking for his son, chased the cat into the greenhouse, and led both young rabbits safely home."
                ],
                "translationsId": [
                    "Suatu pagi yang cerah, Benjamin Bunny kecil duduk di tanggul dan melihat Tuan serta Nyonya McGregor pergi mengendarai kereta kuda mereka. Ia bergegas mengunjungi sepupunya, Peter Rabbit.",
                    "Ia menemukan Peter duduk di hutan berbalut saputangan merah. \"Mengapa kamu tampak begitu sedih, Peter?\" tanya Benjamin. \"Jaket biru dan sepatuku hilang di kebun Tuan McGregor,\" bisik Peter.",
                    "\"Semangatlah!\" kata Benjamin ceria. \"Tuan McGregor sedang pergi seharian! Jika kita kembali sekarang juga, kita akan mudah mengambil pakaianmu!\"",
                    "Bersama-sama, mereka memanjat tembok kebun dan melompat turun ke tanah yang gembur. Segera mereka melihat jaket biru kecil dan sepatu Peter tergantung di orang-orangan sawah yang tinggi.",
                    "\"Lihat, itu dia!\" seru Benjamin. Setelah Peter memakai pakaiannya, Benjamin memetik beberapa bawang untuk dibawa pulang sebagai hadiah bagi ibu Peter.",
                    "Tepat saat mereka hendak pergi, seekor kucing besar muncul dari tikungan! Kedua kelinci yang ketakutan segera bersembunyi di bawah keranjang besar, dan kucing itu duduk tepat di atasnya selama lima jam yang panjang.",
                    "\"Kita terjebak!\" bisik Peter sambil menangis. Saat matahari terbenam, Tuan Bunny Tua datang mencari putranya, mengusir kucing itu ke rumah kaca, dan menuntun kedua kelinci muda itu pulang dengan selamat."
                ]
            },
            {
                "id": "ch-3",
                "title": "3. The Tale of Jemima Puddle-Duck",
                "paragraphs": [
                    "Jemima Puddle-Duck lived on a quiet farm, but she was very unhappy. Whenever she laid eggs, the farmer's wife took them away for a hen to hatch.",
                    "\"I want to hatch my own eggs!\" Jemima declared one day. So she put on her shawl and flew far into the quiet woods to find a safe nesting place.",
                    "In a clearing among tall foxgloves, she met a polite gentleman with sandy whiskers and a bushy tail. She did not know he was really a sly fox!",
                    "\"Good afternoon, Madam,\" the gentleman said smoothly. \"Are you looking for a home? I have a warm shed filled with soft feathers where you will be quite comfortable.\"",
                    "\"Oh, thank you, sir!\" Jemima replied happily. She laid nine white eggs inside the shed and felt proud of her new friend.",
                    "A few days later, the fox smiled hungrily and said, \"Tomorrow, please bring some sage, onions, and parsley for a special dinner!\" Jemima flew back to the farm, where Kep, the friendly collie dog, asked what she was doing.",
                    "When Jemima told him about the polite gentleman and the herbs, Kep barked in alarm! \"That is a fox!\" he cried. Kep and two farmyard puppies rushed to the woods, chased the fox away, and saved Jemima just in time."
                ],
                "translationsId": [
                    "Jemima Puddle-Duck tinggal di sebuah peternakan yang tenang, tetapi ia sangat tidak bahagia. Setiap kali ia bertelur, istri petani mengambilnya untuk dierami ayam.",
                    "\"Aku ingin mengerami telurku sendiri!\" seru Jemima suatu hari. Maka ia mengenakan selendangnya dan terbang jauh ke hutan yang sunyi untuk mencari tempat bersarang yang aman.",
                    "Di tanah lapang di antara bunga-bunga tinggi, ia bertemu seorang pria sopan berkumis cokelat kemerahan dan berekor lebat. Ia tidak tahu bahwa pria itu sebenarnya seekor rubah licik!",
                    "\"Selamat siang, Nyonya,\" kata pria itu dengan manis. \"Apakah Anda sedang mencari tempat tinggal? Saya punya gudang hangat penuh bulu lembut tempat Anda akan merasa sangat nyaman.\"",
                    "\"Oh, terima kasih, Tuan!\" jawab Jemima gembira. Ia bertelur sembilan butir telur putih di dalam gudang dan merasa bangga pada teman barunya.",
                    "Beberapa hari kemudian, rubah itu tersenyum lapar dan berkata, \"Besok, tolong bawakan daun sage, bawang, dan peterseli untuk makan malam istimewa!\" Jemima terbang kembali ke peternakan, di mana Kep, anjing gembala yang ramah, bertanya apa yang sedang ia lakukan.",
                    "Saat Jemima bercerita tentang pria sopan dan bumbu-bumbu itu, Kep menyalak kaget! \"Itu rubah!\" serunya. Kep bersama dua anak anjing peternakan berlari ke hutan, mengusir rubah itu, dan menyelamatkan Jemima tepat waktu."
                ]
            },
            {
                "id": "ch-4",
                "title": "4. The Tale of Mrs. Tiggy-Winkle",
                "paragraphs": [
                    "Once upon a time, a little girl named Lucie lived on a farm. One morning, she could not find her three pocket-handkerchiefs or her clean pinafore.",
                    "\"Where could they be?\" Lucie wondered. She walked up a steep green hill, following small tracks in the grass until she saw white clothes drying on a line.",
                    "She knocked on a tiny door in the hillside. \"Come in!\" called a cheerful voice. Inside stood a plump little woman with bright eyes and a striped petticoat, ironing tiny clothes.",
                    "\"Who are you, please?\" Lucie asked politely. \"I am Mrs. Tiggy-Winkle,\" the little washerwoman smiled, \"and I wash and iron clothes for all the animals on the hill!\"",
                    "Lucie looked around in amazement. \"Look!\" she cried. \"There is Jenny Wren's red jacket, Peter Rabbit's handkerchief, and my own lost pinafore!\"",
                    "Mrs. Tiggy-Winkle folded every piece neatly and poured two warm cups of tea. \"Now let us carry the clean laundry down the hill,\" she said kindly.",
                    "At the bottom of the lane, Lucie turned around to say thank you—and saw only a tiny brown hedgehog trotting quickly into the bushes, while Lucie's clothes were spotless in her arms!"
                ],
                "translationsId": [
                    "Pada zaman dahulu, seorang gadis kecil bernama Lucie tinggal di sebuah peternakan. Suatu pagi, ia tidak dapat menemukan tiga saputangan saku atau celemek bersihnya.",
                    "\"Di mana ya mereka?\" gumam Lucie. Ia berjalan mendaki bukit hijau yang curam, mengikuti jejak kecil di rumput hingga ia melihat pakaian putih dijemur di tali.",
                    "Ia mengetuk pintu mungil di lereng bukit. \"Masuklah!\" panggil suara yang ceria. Di dalam berdiri seorang wanita kecil gemuk bermata cerah dan berrok garis-garis, sedang menyetrika pakaian mungil.",
                    "\"Maaf, siapakah Anda?\" tanya Lucie sopan. \"Saya Nyonya Tiggy-Winkle,\" senyum tukang cuci kecil itu, \"dan saya mencuci serta menyetrika pakaian semua hewan di bukit ini!\"",
                    "Lucie melihat sekeliling dengan takjub. \"Lihat!\" serunya. \"Itu jaket merah Jenny Wren, saputangan Peter Rabbit, dan celemekku sendiri yang hilang!\"",
                    "Nyonya Tiggy-Winkle melipat setiap helai dengan rapi dan menuangkan dua cangkir teh hangat. \"Sekarang mari kita bawa cucian bersih ini menuruni bukit,\" katanya ramah.",
                    "Di ujung jalan setapak, Lucie menoleh ke belakang untuk mengucapkan terima kasih—dan hanya melihat seekor landak cokelat kecil berlari cepat ke dalam semak-semak, sementara pakaian Lucie bersih berkilau di pelukannya!"
                ]
            }
        ]
    }
]
