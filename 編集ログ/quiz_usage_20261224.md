# エスペラント4択　道案内・語釈と日中韓訳の更新

配信版 `2026-12-24-quiz-5`。例文75件、単語6語の計122欄を更新しました。例文の番号は PhraseID、単語は配信用データの0始まりのIDです。学習記録に使うID、レベル、品詞分類、語順の抽選条件は維持しました。

## 例文で使い分けを学ぶ

- 道案内の1833は「角を曲がった先」です。1852の *Ĉe la angulo de la bulvardo* は大通りの角そのものを指します。[PIVの用例](../PIV2020_structured.txt#L5148)も参照できます。
- 1092は犬、ハムスター、猫の話題に合わせてペットを明示しました。1104はハイキングに話題を絞りました。日中韓の訳を教材に使い、参考用の英露欄は変更していません。
- 1698は面接で示す職務内容、2491は目的地まで残っている停車数、3868は劇場の双眼鏡を借りたい旨を明示しました。
- 4399では美容室の予約に *aranĝi rendevuon* を使います。歯科などの *fari rendevuon* も引き続き出題します。

新しい7文は RHVoice の Spomenka で表示文どおりに合成し、24 kHz、モノラル、16ビットPCMで保存しています。教材と同梱音声のほかに、公開Driveの予備音声と対応表も更新しました。再開する問題が持つ旧キーには `mobile_app/sentence-audio/legacy/` の音声を使います。

|例文|変更前|変更後|
|---|---|---|
|1092|Ĉu vi havas dombestojn?|Ĉu vi havas dorlotbestojn?|
|1104|Mi ne pensas, ke piedirado estas agrabla|Mi ne pensas, ke estas agrable ekskursi piede|
|1698|Ĉi tio estas la laborpostena priskribo|Jen la priskribo de la laborposteno|
|1833|Ĉirkaŭ la angulo|Trans la angulo|
|2491|Kiom da haltejoj estas de ĉi tie?|Kiom da haltejoj restas ĝis la celloko?|
|3868|Mi ŝatus preni teatran binoklon|Mi ŝatus pruntepreni teatran binoklon|
|4399|Mi ŝatus fari rendevuon por hartondado|Mi ŝatus aranĝi rendevuon por hartondado|

## 単語の語釈

*-adi* は動詞の不定形、*-ado* は名詞です。1084の *amuzadi min* と1067の *fotografado* が例です。両者が並ぶ問題で区別できるように日中韓の説明を補いました。*-ad-* 自体も残しています。日本語では *pensi*、*drinki*、*riverenci*、*soni* の用法も補いました。

|単語|見出し|言語|変更前|変更後|
|---|---|---|---|---|
|1282|pensi|日|{Ｂ}［自］思う, 考える|{Ｂ}［自・他］思う, 考える（話題は pri …、考えの内容は kion などでも表す）|
|1623|soni|日|{Ｂ}［自］音がする, 音を立てる, 鳴る; ひびく, 聞こえる, 感じられる; （時などを）告げる|{Ｂ}［自］音がする, 音を立てる, 鳴る; ひびく, 聞こえる, 感じられる; ［他］（時などを）告げる|
|2072|drinki|日|{Ｏ}［他］（酒を）飲む; 深酒する, 飲んだくれる|{Ｏ}［自・他］酒を飲む; 深酒する, 飲んだくれる|
|2401|-adi|日|{Ｂ}［接尾辞］（継続・反復する行為を示す）|{Ｂ}［接尾辞＋動詞語尾］（動作の継続・反復を表す不定形）|
|2401|-adi|韓|지속·반복되는 행위를 나타내는 접미사|접미사에 동사 어미가 붙은 형태로, 동작의 지속·반복을 나타내는 동사 원형|
|2401|-adi|中|[后缀] 表示动作持续或反复|[后缀＋动词词尾] 构成动词不定式，表示动作的持续或反复|
|2402|-ado|日|{Ｂ}［接尾辞］（行為・状態・動作の継続を示す）|{Ｂ}［接尾辞＋名詞語尾］（行為そのものや、動作・状態の継続、動作の反復を表す名詞）|
|2402|-ado|韓|행위·상태의 지속, 반복|행위 자체나 동작·상태의 지속, 동작의 반복을 나타내는 명사형|
|2402|-ado|中|[后缀] 表示动作、状态的持续或反复|[后缀＋名词词尾] 构成名词，表示行为本身、动作或状态的持续，或动作的反复|
|2790|riverenci|日|{Ｂ}［自］お辞儀をする|{Ｂ}［自・他］お辞儀をする（相手を直接目的語にする用法もある）|

## 近い意味の選択肢

1578の *Mi estas memstara laboristo* と1587の *Mi laboras memstare* は独立して働く人にどちらも当てはまります。日本語、中国語、韓国語の両方向で、それぞれを正解として出題し、もう一方をその問題の誤答候補から外します。別の文が正解のときには両方を使えます。

## 訳の変更一覧

日33欄、中29欄、韓43欄です。車のスイッチの位置を尋ねる *kie*、物を借りる *lui*、好みを比較する *preferi* などの手掛かりを残しました。

|例文|エスペラント|言語|変更前|変更後|
|---|---|---|---|---|
|230|Dankon pro via gastamo|日|ご親切にしていただき、ありがとうございました。|温かいおもてなしをありがとうございました。|
|240|Tio estis la plej malgranda afero, kiun mi povis fari|中|这是我应该做的。|这是我能做的最起码的事。|
|241|Estas plezuro|日|お役に立てて嬉しいです。|こちらこそ、うれしいです。|
|597|Mi sentas min terure|韓|기분이 정말 안 좋아요.|정말 괴로워요.|
|663|Ĝi estas grandioza|日|素晴らしいです。|壮大ですね。|
|663|Ĝi estas grandioza|韓|정말 멋져요.|정말 웅장하네요.|
|668|Tio estas nekredebla!|日|それはすごいですね！|それは信じられませんね！|
|668|Tio estas nekredebla!|韓|정말 대단하네요!|정말 믿기지 않네요!|
|770|Mi falis de la ŝtuparo|韓|계단에서 넘어졌어요.|계단에서 떨어졌어요.|
|771|Mi perdis multe da sango|日|かなりの出血をしています。|かなりの血を失いました。|
|777|Mi venigos iun, kiu povas helpi|中|我正在找人来帮忙。|我这就叫人来帮忙。|
|881|Pardonu, mi ne aŭdis vian nomon|日|申し訳ありません、お名前をうかがいそびれてしまいました。|すみません、お名前が聞き取れませんでした。|
|1104|Mi ne pensas, ke estas agrable ekskursi piede|韓|저는 걷는 것이 즐겁다고 생각하지 않아요.|하이킹은 그다지 즐겁지 않다고 생각해요.|
|1237|Ĉu mi povas akompani vin hejmen?|日|お送りしましょうか？|お宅までご一緒しましょうか？|
|1238|Ĉe vi aŭ ĉe mi?|日|うちに来る？それとも君の家に行こうか？|君の家にする？ それともうち？|
|1238|Ĉe vi aŭ ĉe mi?|韓|우리 집으로 갈까요, 아니면 당신 집으로 갈까요?|댁으로 갈까요, 아니면 저희 집으로 갈까요?|
|1299|Gratulon al la novgeedzoj!|中|新婚快乐，百年好合！|恭喜两位新人！|
|1305|Varmajn bondezirojn al vi ambaŭ en via geedziĝa tago|韓|두 분의 결혼을 진심으로 축하드립니다.|오늘 결혼하시는 두 분의 앞날을 진심으로 축복합니다.|
|1305|Varmajn bondezirojn al vi ambaŭ en via geedziĝa tago|中|祝你们新婚快乐，百年好合。|在你们大喜的日子里，向二位送上最诚挚的祝福。|
|1449|Ni ŝatus prunti kelkajn lingvistikajn librojn|韓|언어학 관련 서적을 몇 권 대여하고 싶습니다.|언어학 관련 서적을 몇 권 빌리고 싶습니다.|
|1707|Ĉu vi havas laborsperton?|日|何かご経験はありますか？|実務経験はありますか？|
|1707|Ĉu vi havas laborsperton?|韓|경험이 있으신가요?|실무 경험이 있으신가요?|
|1707|Ĉu vi havas laborsperton?|中|你有相关经验吗？|你有工作经验吗？|
|1762|Bonvolu telefoni al mi, se vi havos demandojn|日|ご不明な点がございましたら、お気軽にご連絡ください。|ご不明な点がございましたら、お気軽にお電話ください。|
|1833|Trans la angulo|中|在拐角处。|拐过弯就到了。|
|2151|Ĉu vi dezirus iom da manĝaĵo aŭ trinkaĵo?|韓|음식이나 다과를 드릴까요?|음식이나 음료를 드릴까요?|
|2197|Kie oni ŝaltas la antaŭlumojn?|中|车灯怎么打开？|前照灯的开关在哪儿？|
|2202|Mi ŝatus lui mopedon|韓|스쿠터를 대여하고 싶어요.|모페드(소형 오토바이)를 한 대 빌리고 싶어요.|
|2202|Mi ŝatus lui mopedon|中|我想租一辆踏板摩托车。|我想租一辆轻便摩托车。|
|2209|Mi ŝatus lui aŭton kun ŝoforo|韓|운전기사가 포함된 차량을 대여하고 싶어요.|운전기사가 딸린 차를 빌리고 싶어요.|
|2214|Kie oni ŝaltas la direktomontrilojn?|中|转向灯怎么打开？|转向灯的开关在哪儿？|
|2215|Mi montros al vi la regilojn|日|操作方法をご案内します。|車の操作装置をご案内します。|
|2215|Mi montros al vi la regilojn|韓|조작 방법을 알려드릴게요.|차량의 조작 장치를 보여 드릴게요.|
|2215|Mi montros al vi la regilojn|中|我来给你演示一下操作方法。|我给您指一下车上的各种操控装置。|
|2224|Kie oni ŝaltas la viŝilojn?|中|雨刷怎么打开？|雨刷的开关在哪儿？|
|2346|Io ne estas en ordo kun la stirmekanismo|中|方向好像有点问题。|转向系统好像出了点问题。|
|2415|Mi ŝatus pensiulan revenbileton al Bukareŝto|日|ブカレスト行きのシニア割引の往復切符をお願いします。|ブカレスト行きの年金受給者向けの往復切符をお願いします。|
|2415|Mi ŝatus pensiulan revenbileton al Bukareŝto|韓|시니어 요금으로 부쿠레슈트행 왕복 티켓을 부탁합니다.|연금 수급자용 부쿠레슈트행 왕복표 한 장 주세요.|
|2415|Mi ŝatus pensiulan revenbileton al Bukareŝto|中|我想要一张去布加勒斯特的老年人往返票。|我想买一张去布加勒斯特的往返票，按养老金领取者的票价算。|
|2428|Ĉu la trajno alvenos ĝustatempe?|日|電車は時間通りに来ていますか？|電車は定刻どおりに到着しますか？|
|2428|Ĉu la trajno alvenos ĝustatempe?|中|火车准时吗？|火车会准时到站吗？|
|2456|Mi ŝatus pensiulan unudirektan bileton al Milano|日|ミラノまでのシニア用片道切符をお願いします。|ミラノ行きの年金受給者向けの片道切符をお願いします。|
|2456|Mi ŝatus pensiulan unudirektan bileton al Milano|韓|밀라노행 노인 편도 승차권 한 장 주세요.|연금 수급자용 밀라노행 편도 승차권 한 장 주세요.|
|2456|Mi ŝatus pensiulan unudirektan bileton al Milano|中|我想要一张去米兰的老年人单程票。|我想买一张去米兰的单程票，按养老金领取者的票价算。|
|2491|Kiom da haltejoj restas ĝis la celloko?|日|ここから何停留所ありますか？|ここから目的地まであと何駅ですか？|
|2491|Kiom da haltejoj restas ĝis la celloko?|韓|여기서 몇 정거장 남았어요?|여기서 목적지까지 몇 정거장 남았어요?|
|2491|Kiom da haltejoj restas ĝis la celloko?|中|离这里还有几站？|从这里到目的地还有几站？|
|2499|Laŭpeta haltejo|日|リクエストストップ|乗り降りの希望があるときだけ停まる停留所|
|2499|Laŭpeta haltejo|韓|요청 정차|승하차 요청이 있을 때만 서는 정류장|
|2701|Je kioma horo vi fermas?|日|何時に施錠しますか？|何時に入口を閉めますか？|
|2701|Je kioma horo vi fermas?|韓|언제 문을 잠그시나요?|몇 시에 출입문을 닫으시나요?|
|2707|Je kioma horo estas servataj matenmanĝo, tagmanĝo kaj vespermanĝo?|韓|식사는 언제 제공되나요?|아침, 점심, 저녁 식사는 각각 몇 시에 제공되나요?|
|2707|Je kioma horo estas servataj matenmanĝo, tagmanĝo kaj vespermanĝo?|中|请问用餐时间是几点？|请问早、中、晚餐分别几点供应？|
|2941|Teon, mi petas|日|紅茶をお願いします。|お茶をお願いします。|
|3047|Kiel antaŭmanĝaĵon mi prenos la farĉitajn fungojn|日|前菜には、マッシュルームの詰め物をお願いします。|前菜には、詰め物をしたマッシュルームをお願いします。|
|3187|Ĉu vi havas fajrilon?|日|火をお持ちですか？|ライターをお持ちですか？|
|3187|Ĉu vi havas fajrilon?|韓|불 좀 있으세요?|라이터 있으세요?|
|3187|Ĉu vi havas fajrilon?|中|你有火吗？|你有打火机吗？|
|3223|Mi prenos la ŝafidaĵon|韓|양고기로 할게요.|어린 양고기로 할게요.|
|3223|Mi prenos la ŝafidaĵon|中|我要一份羊肉。|我要一份羊羔肉。|
|3238|Li preferas salitan moruon|日|彼は塩漬けのタラが好きです。|彼は塩漬けのタラのほうが好きです。|
|3346|Ŝi preferas fiŝon kun petrosela saŭco|日|彼女はパセリソースのかかった魚料理が好きです。|彼女はパセリソースをかけた魚料理のほうが好きです。|
|3346|Ŝi preferas fiŝon kun petrosela saŭco|中|她喜欢配欧芹酱的鱼。|她更喜欢配欧芹酱的鱼。|
|3378|Ŝi preferas teon kun artefarita dolĉigilo|日|彼女は人工甘味料を入れた紅茶が好きです。|彼女は人工甘味料入りのお茶のほうが好きです。|
|3378|Ŝi preferas teon kun artefarita dolĉigilo|中|她喜欢在茶里加代糖。|她更喜欢喝加了人工甜味剂的茶。|
|3444|Ne, oni devas ilin kemie purigi|日|いいえ、それらはクリーニングに出さなければなりません。|いいえ、ドライクリーニングが必要です。|
|3473|Mi bezonas paron da mokasenoj|日|モカシンを一足欲しいです。|モカシンが一足必要です。|
|3473|Mi bezonas paron da mokasenoj|中|我需要一双鹿皮鞋。|我需要一双莫卡辛鞋。|
|3558|Ni povas mendi ĝin por vi|日|ご注文を承ることができます。|こちらでお取り寄せできます。|
|3702|Kiom kostas bukedeto da tulipoj?|日|チューリップの花束はおいくらですか？|チューリップの小さな花束はおいくらですか？|
|3702|Kiom kostas bukedeto da tulipoj?|韓|튤립 한 다발은 얼마인가요?|튤립으로 만든 작은 꽃다발은 얼마인가요?|
|3702|Kiom kostas bukedeto da tulipoj?|中|一束郁金香多少钱？|一小束郁金香多少钱？|
|3896|Ĉu ni mendu iujn trinkaĵojn por la interakto?|中|我们要不要在中场休息时点些饮料？|我们要不要点些饮料，等中场休息时喝？|
|3917|Ĉu estas enirkotizo?|中|需要门票吗？|入场要收费吗？|
|3981|Ĉu mi povas lui sunseĝon?|韓|선베드를 대여할 수 있나요?|선베드를 빌릴 수 있나요?|
|3982|Ĉu mi povas lui akvoskiojn?|韓|수상스키를 대여할 수 있나요?|수상스키를 빌릴 수 있나요?|
|3989|Mi ŝatus lui kanuon|韓|카누를 대여하고 싶어요.|카누를 빌리고 싶어요.|
|3990|Kie mi povas lui surfotabulon?|韓|서핑보드를 어디에서 대여할 수 있나요?|서핑보드를 어디에서 빌릴 수 있나요?|
|3994|Ĉu mi povas lui plonĝkostumon kaj ekipaĵon?|韓|잠수복과 장비를 대여할 수 있나요?|잠수복과 장비를 빌릴 수 있나요?|
|3998|Kiom kostas lui surfotabulon?|韓|서핑보드를 대여하는 데 비용이 얼마나 드나요?|서핑보드를 빌리는 데 얼마가 드나요?|
|3999|Kiom kostas lui plonĝkostumon por unu tago?|韓|하루에 웻슈트를 대여하는 데 비용이 얼마나 드나요?|웻슈트를 하루 빌리려면 얼마가 드나요?|
|4050|Oni povas lui skiojn kaj botojn|韓|스키와 부츠를 대여할 수 있습니다.|스키와 부츠를 빌릴 수 있습니다.|
|4059|Kiom kostas lui la tenisejon?|韓|코트를 대여하는 데 드는 비용이 얼마인가요?|테니스 코트 대여료는 얼마인가요?|
|4060|Ĉu eblas lui tenisan rakedon?|韓|테니스 라켓을 대여할 수 있나요?|테니스 라켓을 빌릴 수 있나요?|
|4070|Kie mi povas lui golfbastonojn kaj golfĉaron?|韓|클럽과 카트를 어디에서 대여할 수 있나요?|골프채와 카트는 어디에서 빌릴 수 있나요?|
|4101|Jes, mi ludis pianon dum kvin jaroj|中|是的，我已经弹钢琴五年了。|是的，我弹过五年钢琴。|
|4130|Ĉu estas tendoj lueblaj?|韓|대여할 수 있는 텐트가 있나요?|빌릴 수 있는 텐트가 있나요?|
|4318|Mi volas trovi loĝejon por lui|韓|임대할 아파트를 찾고 싶어요.|세를 얻어 살 집을 구하고 싶어요.|
|4329|Ĉu vi serĉas loĝejon por aĉeti aŭ por lui?|韓|구매를 원하시나요, 아니면 임대를 원하시나요?|집을 사려고 하세요, 아니면 빌리려고 하세요?|
|4336|Mi ŝatus lui apartamenton kun du dormoĉambroj|韓|침실이 두 개 있는 아파트를 임대하고 싶어요.|침실이 두 개인 아파트를 빌리고 싶어요.|
|4351|Kiom longe ĝi jam estas sur la merkato?|日|市場に出てからどのくらい経ちますか？|この物件が出てからどのくらい経ちますか？|
|4351|Kiom longe ĝi jam estas sur la merkato?|中|上市多久了？|这套房子挂牌多久了？|
|4353|Ĉu eblas lui garaĝon?|韓|차고를 임대할 수 있나요?|차고를 빌릴 수 있나요?|
|4493|Mi ne povos fari tion dum almenaŭ du semajnoj|日|2週間はできそうにありません。|少なくとも2週間はできそうにありません。|
|4493|Mi ne povos fari tion dum almenaŭ du semajnoj|韓|2주 동안은 할 수 없을 것 같아요.|적어도 2주 동안은 그 일을 할 수 없을 것 같아요.|
|4493|Mi ne povos fari tion dum almenaŭ du semajnoj|中|我两个星期内都没法做这件事。|我至少两周内都没法做这件事。|
|4494|Mi timas, ke ĝi ne estas riparebla|日|申し訳ありませんが、修理は難しいようです。|残念ながら、これは修理できそうにありません。|
|4736|Ĉu vi povus voĉlegi la literojn sur la tabulo?|日|表の文字を読んでいただけますか？|視力表の文字を声に出して読んでいただけますか？|
|4736|Ĉu vi povus voĉlegi la literojn sur la tabulo?|韓|차트에 있는 글자들을 읽어 주시겠어요?|시력표에 있는 글자를 소리 내어 읽어 주시겠어요?|
|4905|Ĉu vi legis la novaĵojn hodiaŭ?|日|今日のニュースはもう見ましたか？|今日はニュースをもう読みましたか？|
|4905|Ĉu vi legis la novaĵojn hodiaŭ?|韓|오늘 뉴스 보셨나요?|오늘 뉴스 기사 읽어 보셨어요?|
|4979|Mi antaŭĝojas baldaŭ revidi vin!|日|お会いできるのを楽しみにしています！|近いうちにまたお会いできるのを楽しみにしています！|
|4979|Mi antaŭĝojas baldaŭ revidi vin!|韓|곧 뵙기를 기대합니다!|곧 다시 뵙기를 기대합니다!|
|4979|Mi antaŭĝojas baldaŭ revidi vin!|中|期待很快见到你！|期待很快能再见到你！|
|5147|La vento ĉesis|韓|바람이 잦아들었어요.|바람이 멎었어요.|

## 検証方法

更新時にはREADMEの手順でCSVから教材と音声対応表を再生成します。単語の説明と例文訳がCSVと各言語のJSONで一致し、変更のない音声キーが維持されることを確認します。回帰テストは `npm run test:unit`、`npm run test:client`、音声を含む配信ファイルの確認は `python3 tools/validate_mobile_assets.py --strict-warnings` で実行できます。
