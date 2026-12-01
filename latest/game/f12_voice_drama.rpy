# Fatal Twelve 한국어 패치 — 특전 드라마 CD (Kickstarter Special Mini Voice Drama)
# 추가 파일 하나. system.rpa / scenario.rpa / sounds.rpa 를 바꾸지 않으며 음원(.wav)은 동봉하지 않는다.
# 사용자의 게임 폴더(DLC/Fatal Twelve Mini Voice Drama/WAV 등)에 공식 특전 WAV 음원이 있으면
# 자동으로 인식해 음성 재생 + 실시간 자막 동기화를 활성화하고, 없으면 대본 열람 모드로 동작한다.

init -1 python:
    import os as _f12_vd_os
    import struct as _f12_vd_struct
    import time as _f12_vd_time

    F12_VD_GOLD = u"#d9b65c"
    F12_VD_GOLD_DIM = u"#a88b43"
    F12_VD_GOLD_BG = u"#d9b65c2e"
    F12_VD_CRIMSON = u"#c0392b"
    F12_VD_CHANNEL = "f12_vd"
    F12_VD_VPREFIX = "__f12_vd__/"

    F12_VD_DATA = {u"title_ko": u"특전 드라마 CD", u"subtitle_ko": u"Kickstarter Special Drama CD", u"booklet": {u"cast": [{u"role_jp": u"獅子舞 凛火", u"role_ko": u"시시마이 린카", u"cv_jp": u"松井 恵理子", u"cv_ko": u"마쓰이 에리코", u"spoiler": False}, {u"role_jp": u"日辻 直未", u"role_ko": u"히츠지 나오미", u"cv_jp": u"角元 明日香", u"cv_ko": u"가쿠모토 아스카", u"spoiler": False}, {u"role_jp": u"未島 海晴", u"role_ko": u"미시마 미하루", u"cv_jp": u"駒形 友梨", u"cv_ko": u"고마가타 유리", u"spoiler": False}, {u"role_jp": u"運命の女神パルカ", u"role_ko": u"운명의 여신 파르카", u"cv_jp": u"野村 香菜子", u"cv_ko": u"노무라 가나코", u"spoiler": False}, {u"role_jp": u"小熊 真央", u"role_ko": u"오구마 마오", u"cv_jp": u"七瀬 めぐみ", u"cv_ko": u"나나세 메구미", u"spoiler": False}, {u"role_jp": u"ダイアナ・ハリソン", u"role_ko": u"다이아나 해리슨", u"cv_jp": u"野村 香菜子", u"cv_ko": u"노무라 가나코", u"spoiler": True}, {u"role_jp": u"リンダ・ハリソン", u"role_ko": u"린다 해리슨", u"cv_jp": u"遠山 羽純", u"cv_ko": u"도야마 하즈미", u"spoiler": True}, {u"role_jp": u"レテ", u"role_ko": u"레테", u"cv_jp": u"長塚 コト", u"cv_ko": u"나가쓰카 고토", u"spoiler": True}, {u"role_jp": u"レオ／レテ（猫）", u"role_ko": u"레오 / 레테(고양이)", u"cv_jp": u"リンネ", u"cv_ko": u"린네", u"spoiler": True}], u"staff": [{u"role_jp": u"シナリオ", u"role_ko": u"시나리오", u"name_jp": u"あけお", u"name_ko": u"아케오"}, {u"role_jp": u"音楽", u"role_ko": u"음악", u"name_jp": u"Low", u"name_ko": u"Low"}, {u"role_jp": u"音響制作", u"role_ko": u"음향 제작", u"name_jp": u"株式会社Giraffe", u"name_ko": u"주식회사 Giraffe"}]}, u"tracks": [{u"id": 1, u"wav_filename": u"01_A_Day_in_the_Life_of_the_Goddess.wav", u"duration_sec": 460.7, u"title_jp": u"女神の平日", u"title_en": u"A Day in the Life of the Goddess", u"title_ko": u"여신의 평일", u"summary_jp": u"選定がない平日の昼。女神パルカは、一体どう過ごしているのだろうか？", u"summary_ko": u"선정이 없는 평일 낮. 여신 파르카는 과연 어떻게 시간을 보내고 있을까?", u"spoiler": False, u"lines": [{u"index": 1, u"page": 1, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"KICKSTARTER特典ドラマCD、女神の平日。", u"text_ko": u"KICKSTARTER 특전 드라마 CD, 여신의 평일.", u"start_sec": 0.5, u"end_sec": 12.7}, {u"index": 2, u"page": 1, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"ふぁーあ。ヒマ。ヒマ。あー、ヒマですわ。", u"text_ko": u"하아암. 한가해. 한가해. 아아, 한가하답니다.", u"start_sec": 12.7, u"end_sec": 22.35}, {u"index": 3, u"page": 1, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"今日はまだ火曜日。皆サマがいらっしゃるまでにまだ水木金……あー、数えるのも面倒ですわ。ヒマですけれど。", u"text_ko": u"오늘은 아직 화요일. 여러분께서 오시기까지 아직 수, 목, 금…… 아아, 세는 것도 귀찮답니다. 한가하긴 하지만요.", u"start_sec": 22.35, u"end_sec": 36.6}, {u"index": 4, u"page": 1, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"掃除もお洗濯も終わってしまいましたし、やることと言ったら……あ、そうだ。", u"text_ko": u"청소도 빨래도 다 끝내 버렸고, 할 만한 일이라 하면…… 아, 그렇지.", u"start_sec": 36.6, u"end_sec": 46.7}, {u"index": 5, u"page": 1, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"テレビドラマを見ましょう。火曜日のお昼過ぎは、ドロドロとした人間サマ模様が見られるので楽しみなのですわよね。", u"text_ko": u"TV 드라마를 보도록 하죠. 화요일 낮 시간대에는 질척질척한 인간님들의 군상을 볼 수 있어서 무척 기대된단 말이죠.", u"start_sec": 46.7, u"end_sec": 55.65}, {u"index": 6, u"page": 1, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"先週は主人公のＯＬの交際相手が実は既婚者で修羅場……と思いきや、実は主人公も結婚していてダブル不倫していたという叙述トリックに驚かされました。", u"text_ko": u"지난주에는 주인공인 여직원의 교제 상대가 사실은 기혼자여서 아수라장이 벌어지는가…… 싶었더니, 사실은 주인공도 결혼한 상태여서 이중 불륜을 저지르고 있었다는 서술 트릭에 깜짝 놀랐지 뭐예요.", u"start_sec": 55.65, u"end_sec": 69.55}, {u"index": 7, u"page": 1, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"予告では、さらにもう一人が加わってトリプル不倫になるとか……。", u"text_ko": u"예고편에서는 거기에 한 사람이 더 끼어들어 삼중 불륜이 된다나 봐요…….", u"start_sec": 69.55, u"end_sec": 77.5}, {u"index": 8, u"page": 1, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"リモコンリモコン……あれ、どこに置いたのでしたっけ？", u"text_ko": u"리모컨, 리모컨…… 어라, 어디에 두었더라?", u"start_sec": 77.5, u"end_sec": 85.05}, {u"index": 9, u"page": 1, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"ああ、座布団の下に隠れていましたわ、もう。", u"text_ko": u"아아, 방석 밑에 숨어 있었군요, 참.", u"start_sec": 85.05, u"end_sec": 89.4}, {u"index": 10, u"page": 1, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"おせんべいもありましたわね。せっかくですしお茶も淹れましょう。万全の状態で見ないと、制作者サマに失礼ですものね。", u"text_ko": u"센베이도 있었지요. 모처럼이니 차도 우려내도록 하죠. 만전의 상태로 시청하지 않으면 제작자님께 실례니까요.", u"start_sec": 89.4, u"end_sec": 101.0}, {u"index": 11, u"page": 1, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"あーよっこいしょ……。", u"text_ko": u"자, 영차…….", u"start_sec": 101.0, u"end_sec": 106.95}, {u"index": 12, u"page": 1, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"あら、あちらは天気がよいことですわね。", u"text_ko": u"어머, 저쪽은 날씨가 참 좋군요.", u"start_sec": 106.95, u"end_sec": 115.95}, {u"index": 13, u"page": 2, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"ふぁーあ。こんな日はお散歩ができたらいいと思いますけれど、勿体無いですわ。", u"text_ko": u"하아암. 이런 날에는 산책이라도 할 수 있으면 좋으련만, 참 아깝답니다.", u"start_sec": 115.95, u"end_sec": 126.0}, {u"index": 14, u"page": 2, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"さて、お紅茶を淹れましょ、ふふっ。", u"text_ko": u"자, 그럼 홍차를 우려 볼까요, 후훗.", u"start_sec": 126.0, u"end_sec": 129.25}, {u"index": 15, u"page": 2, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"最高のダージリンティーを最高のティーポットで淹れて、最高のティーカップでシェイクスピアを読みながら楽しむ。", u"text_ko": u"최고의 다질링 티를 최고의 티포트로 우려내어, 최고의 찻잔으로 셰익스피어를 읽으며 즐긴다.", u"start_sec": 129.25, u"end_sec": 143.55}, {u"index": 16, u"page": 2, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"――って、本日はドラマですけれども。", u"text_ko": u"――라고는 해도, 오늘은 드라마지만요.", u"start_sec": 143.55, u"end_sec": 145.85}, {u"index": 17, u"page": 2, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"どちらにせよ、お暇を潰すには最高の過ごし方でございますわ。", u"text_ko": u"어느 쪽이든, 무료함을 달래기에는 더할 나위 없이 훌륭한 방법이랍니다.", u"start_sec": 145.85, u"end_sec": 151.3}, {u"index": 18, u"page": 2, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"さて、と。ではまずお湯を沸かして……。", u"text_ko": u"자, 그럼. 우선 물을 끓이고…….", u"start_sec": 151.3, u"end_sec": 161.6}, {u"index": 19, u"page": 2, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"お湯の温度は95度が丁度いいのですわ。85度……もう少しですわね……92度……もうちょっと……97度……", u"text_ko": u"물 온도는 95도가 딱 적당하답니다. 85도…… 조금만 더군요…… 92도…… 조금만 더…… 97도……", u"start_sec": 161.6, u"end_sec": 176.15}, {u"index": 20, u"page": 2, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"ああ、少し越してしまいましたわ。ちょっと冷ましまして……94度、惜しいですわっ！", u"text_ko": u"아아, 살짝 넘겨 버렸군요. 조금 식혀서…… 94도, 아깝답니다!", u"start_sec": 176.15, u"end_sec": 189.85}, {u"index": 21, u"page": 2, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"今度は98度……もうっ、もうっ！　いいですわ。先に茶葉を用意いたしましょう。", u"text_ko": u"이번에는 98도…… 아아 참, 정말! 됐답니다. 먼저 찻잎부터 준비하도록 하죠.", u"start_sec": 189.85, u"end_sec": 197.1}, {u"index": 22, u"page": 2, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"ティースプーン山盛り一杯。山の頂点はスプーンのへりから３ミリ……でしたわね。これが中々難しいのですわ。", u"text_ko": u"티스푼으로 수북이 한 스푼. 봉우리 정점은 스푼 가장자리에서 3밀리미터……였지요. 이게 꽤 어렵단 말이죠.", u"start_sec": 197.1, u"end_sec": 208.95}, {u"index": 23, u"page": 2, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"お紅茶のリーフは形が一定ではございませんから……３枚くらい足りませんわ……ううん、これでは大きくて……もう少し小さいものを入れないときっちりになりませ……", u"text_ko": u"홍차 잎은 모양이 일정하지 않으니까요…… 세 장 정도 부족하군요…… 아뇨, 이건 너무 크고…… 조금만 더 작은 잎을 넣어야 딱 맞겠……", u"start_sec": 208.95, u"end_sec": 227.8}, {u"index": 24, u"page": 2, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"きゃあっ、お湯の火を止め忘れてしまいましたっ。沸騰してポットからお湯が溢れてきてしまいましたわ！", u"text_ko": u"꺄앗, 물 끓이던 불 끄는 걸 깜빡해 버렸어요! 물이 펄펄 끓어서 포트 밖으로 넘쳐흐르고 말았답니다!", u"start_sec": 227.8, u"end_sec": 237.0}, {u"index": 25, u"page": 2, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"ああんっ。今度は葉っぱをぶちまけてしまいました！", u"text_ko": u"아아앙! 이번엔 찻잎까지 쏟아 버렸지 뭐예요!", u"start_sec": 237.0, u"end_sec": 243.7}, {u"index": 26, u"page": 2, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"せっかくお片づけをしましたのに、これではやり直しですわ。", u"text_ko": u"모처럼 정리를 다 해 두었는데, 이래서야 다시 치워야겠군요.", u"start_sec": 243.7, u"end_sec": 247.9}, {u"index": 27, u"page": 2, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"はぁ、もうっ。一転して憂鬱な気分でございます。もう、ティーバッグで淹れましょうか。", u"text_ko": u"하아, 정말. 순식간에 우울한 기분이 되어 버렸답니다. 그냥 티백으로 우릴까요.", u"start_sec": 247.9, u"end_sec": 257.7}, {u"index": 28, u"page": 3, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"そもそもお菓子はおせんべいでしたわね。お紅茶よりも緑茶の方が合いますね。", u"text_ko": u"애초에 다과가 센베이였지요. 홍차보다는 녹차가 더 잘 어울리겠네요.", u"start_sec": 257.7, u"end_sec": 266.6}, {u"index": 29, u"page": 3, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"あら、いいお煎茶がありましたわ。", u"text_ko": u"어머, 좋은 센차가 있었군요.", u"start_sec": 266.6, u"end_sec": 271.0}, {u"index": 30, u"page": 3, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"それでは、今日はこちらを入れましょう。急須はえっと……どこでしたっけ？　ええい、ティーポットでいいですわ。", u"text_ko": u"그러면 오늘은 이걸로 우리도록 하죠. 다관은 어디 보자…… 어디에 두었더라? 에이, 그냥 티포트로 하면 되겠어요.", u"start_sec": 271.0, u"end_sec": 283.0}, {u"index": 31, u"page": 3, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"茶葉の量はティースプーン山盛り２杯ですわね。山の頂点が今度は２ミリで……", u"text_ko": u"찻잎 양은 티스푼으로 수북이 두 스푼이지요. 봉우리 정점이 이번에는 2밀리미터니까……", u"start_sec": 283.0, u"end_sec": 292.35}, {u"index": 32, u"page": 3, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"お湯も沸かしませんと！　今度は80度が適温ですから、さっきの残りを使いまして。", u"text_ko": u"물도 끓여야지요! 이번에는 80도가 적정 온도이니, 아까 남은 물을 써서…….", u"start_sec": 292.35, u"end_sec": 300.75}, {u"index": 33, u"page": 3, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"82度……それに茶葉もきっちり測れませんわ！　もう！", u"text_ko": u"82도…… 게다가 찻잎도 딱 맞게 재지지가 않잖아요! 정말!", u"start_sec": 300.75, u"end_sec": 308.4}, {u"index": 34, u"page": 3, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"やめやめ。もう今日はお水にしますわ！結局、無味無臭なお水が一番いいのですわ。素材の味がはっきり分かるのです。", u"text_ko": u"그만, 그만. 그냥 오늘은 물로 하겠어요! 결국 무미무취한 물이 제일 좋은 법이랍니다. 재료 본연의 맛이 또렷하게 느껴지니까요.", u"start_sec": 308.4, u"end_sec": 319.15}, {u"index": 35, u"page": 3, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"あー、おせんべい、お水、これが最高なのですわ。", u"text_ko": u"아아, 센베이에 물, 이게 최고랍니다.", u"start_sec": 319.15, u"end_sec": 323.85}, {u"index": 36, u"page": 3, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"マジ疲れましたわ。だるーですわ。", u"text_ko": u"진짜 지쳤답니다. 나른하군요.", u"start_sec": 323.85, u"end_sec": 328.6}, {u"index": 37, u"page": 3, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"ばりばり、ばりばり……", u"text_ko": u"와작와작, 와작와작……", u"start_sec": 328.6, u"end_sec": 337.35}, {u"index": 38, u"page": 3, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"ふあー、ヒマ。ヒマですわ。お腹もいっぱいになってしまいましたし、もうニュースしかやっていませんし。", u"text_ko": u"하아암, 한가해. 한가하답니다. 배도 불러 버렸고, 이제 뉴스밖에 안 하고요.", u"start_sec": 337.35, u"end_sec": 353.75}, {u"index": 39, u"page": 3, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"通販もここでは送料無料になりませんし、ご本も買えませんわ。", u"text_ko": u"통신판매도 이곳까지는 무료 배송이 안 되니, 책도 살 수가 없답니다.", u"start_sec": 353.75, u"end_sec": 361.05}, {u"index": 40, u"page": 3, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"あと何日経てば皆サマがいらっしゃるのでしょう。女神には睡眠が必要ありませんし、はぁー、ですわ。", u"text_ko": u"앞으로 며칠이나 더 지나야 여러분께서 오실까요. 여신에게는 수면도 필요 없으니, 하아…… 한숨만 나오는군요.", u"start_sec": 361.05, u"end_sec": 372.15}, {u"index": 41, u"page": 3, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"ヒマ。ヒマヒマ。ヒマですわぁ。", u"text_ko": u"한가해. 한가해, 한가해. 한가하답니다아.", u"start_sec": 372.15, u"end_sec": 376.0}, {u"index": 42, u"page": 3, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"大時計の傷の数でも数えていれば、《女神の選定》の日がやってきますかねぇ。", u"text_ko": u"큰 시계에 난 흠집 수라도 세고 있으면 ≪여신의 선정≫ 날이 찾아오려나요.", u"start_sec": 376.0, u"end_sec": 383.35}, {u"index": 43, u"page": 3, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"ひとーつ、ふたーつ、みーっつ……", u"text_ko": u"하나아, 두울, 세엣……", u"start_sec": 383.35, u"end_sec": 393.3}, {u"index": 44, u"page": 4, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"二千五百三十万四千九百二十一、二千五百三十万四千九百二十二、二千五百三十万四千九百二十三、二千五百三十万四千九百二十四……", u"text_ko": u"이천오백삼십만 사천구백이십일, 이천오백삼십만 사천구백이십이, 이천오백삼십만 사천구백이십삼, 이천오백삼십만 사천구백이십사……", u"start_sec": 393.3, u"end_sec": 416.45}, {u"index": 45, u"page": 4, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"うふ、うふふふ、うふふふふ……", u"text_ko": u"우후, 우후후후, 우후후후후……", u"start_sec": 416.45, u"end_sec": 426.55}, {u"index": 46, u"page": 4, u"speaker_jp": u"パルカ", u"speaker_ko": u"파르카", u"text_jp": u"ああ、ヒマですわ……", u"text_ko": u"아아, 한가하답니다……", u"start_sec": 426.55, u"end_sec": 436.9}, {u"index": 47, u"page": 4, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"うわあああっ！", u"text_ko": u"우와아아앗!", u"start_sec": 436.9, u"end_sec": 439.65}, {u"index": 48, u"page": 4, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"ゆ、夢……？　はは、そうだよね。女神に時間なんて概念関係ないよね。", u"text_ko": u"꾸, 꿈……? 하하, 그렇지. 여신한테 시간 같은 개념이 상관있을 리가 없잖아.", u"start_sec": 439.65, u"end_sec": 451.45}, {u"index": 49, u"page": 4, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"ホントに夢……だよね……？", u"text_ko": u"진짜 꿈…… 맞지……?", u"start_sec": 451.45, u"end_sec": 458.6}]}, {u"id": 2, u"wav_filename": u"02_May_6th.wav", u"duration_sec": 1156.5, u"title_jp": u"5月6日", u"title_en": u"May 6th", u"title_ko": u"5월 6일", u"summary_jp": u"本編では描かれなかった、スターダストキングダムで過ごす凛火一行。みんなの意外な一面が明らかに？", u"summary_ko": u"본편에서는 그려지지 않았던, 스타더스트 킹덤에서 시간을 보내는 린카 일행. 모두의 의외의 일면이 밝혀진다?", u"spoiler": False, u"lines": [{u"index": 1, u"page": 5, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"KICKSTARTER特典ドラマCD、５月６日。", u"text_ko": u"KICKSTARTER 특전 드라마 CD, 5월 6일.", u"start_sec": 0.55, u"end_sec": 10.5}, {u"index": 2, u"page": 5, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『５月６日。ゴールデンウィークの最終日』", u"text_ko": u"『5월 6일. 골든위크의 마지막 날』", u"start_sec": 10.5, u"end_sec": 15.1}, {u"index": 3, u"page": 5, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『わたし、日辻直未は真央先輩に誘われて、凛火先輩、未島先輩と、首都圏に位置するスターダストキングダムという遊園地を訪れています』", u"text_ko": u"『저, 히츠지 나오미는 마오 선배의 권유로 린카 선배, 미시마 선배와 함께 수도권에 위치한 스타더스트 킹덤이라는 유원지에 놀러 왔습니다』", u"start_sec": 15.1, u"end_sec": 28.1}, {u"index": 4, u"page": 5, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『連休の最後に混雑しないはずがなく、わたしたちが遊園地に入場したのは、間もなくお昼ご飯の時間という頃』", u"text_ko": u"『연휴 마지막 날에 붐비지 않을 리가 없어서, 저희가 유원지에 입장한 건 곧 점심시간이 다 되어 갈 무렵이었습니다』", u"start_sec": 28.1, u"end_sec": 36.6}, {u"index": 5, u"page": 5, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『待ってる間はちょっとだけ並び疲れはしましたけれど、ずっとせんぱいたちと話していて、退屈なんてしませんでした！』", u"text_ko": u"『기다리는 동안 줄 서느라 조금 지치기는 했지만, 내내 선배들과 이야기를 나누다 보니 지루할 틈이 전혀 없었어요!』", u"start_sec": 36.6, u"end_sec": 48.95}, {u"index": 6, u"page": 5, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"さて、と。まずこれで優先のチケットを取れたね。", u"text_ko": u"자, 그럼. 일단 이걸로 우선 입장 티켓은 뽑았네.", u"start_sec": 48.95, u"end_sec": 57.4}, {u"index": 7, u"page": 5, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"すっごい混雑で、思った以上に大仕事だったねぇ。うちらは一時間後くらいに乗れるけど、次のはもう夜になっちゃってるよ。", u"text_ko": u"엄청나게 붐벼서 생각보다 더 큰일이었네~. 우리는 한 시간 뒤쯤에 탈 수 있겠지만, 다음 티켓은 벌써 밤 시간대야.", u"start_sec": 57.4, u"end_sec": 72.15}, {u"index": 8, u"page": 5, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"でも、このチケットがあれば並ばずに乗れますもんね！　一つでも乗れるから、いい方……なんでしょうか？", u"text_ko": u"그래도 이 티켓이 있으면 줄 안 서고 탈 수 있잖아요! 하나라도 탈 수 있으니 그나마 다행……인 걸까요?", u"start_sec": 72.15, u"end_sec": 81.6}, {u"index": 9, u"page": 5, u"speaker_jp": u"海晴", u"speaker_ko": u"미하루", u"text_jp": u"ここのフリーフォール系のアトラクションは特に人気があるみたいだから、普通に並ぶと180分……３時間待ちになっているね。", u"text_ko": u"여긴 프리폴 계열 어트랙션이 특히 인기가 많은 모양이라, 그냥 줄을 서면 180분…… 세 시간 대기로 되어 있네.", u"start_sec": 81.6, u"end_sec": 90.15}, {u"index": 10, u"page": 5, u"speaker_jp": u"海晴", u"speaker_ko": u"미하루", u"text_jp": u"それを考えると、悪くはないというところかな。", u"text_ko": u"그걸 생각하면 나쁘지 않은 셈이려나.", u"start_sec": 90.15, u"end_sec": 95.45}, {u"index": 11, u"page": 5, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"そういえば、アプリで混雑状況が見られるんだったっけ？", u"text_ko": u"그러고 보니 앱으로 혼잡 상황을 볼 수 있다고 했던가?", u"start_sec": 95.45, u"end_sec": 101.5}, {u"index": 12, u"page": 5, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"真央様はもちろん、ダウンロードしてきたよ～。えっと、うわ、軒並み60分待ち超えてる。", u"text_ko": u"이 마오 님께서는 당연히 다운로드해 왔지~. 어디 보자, 우와, 죄다 대기 시간이 60분을 넘어가네.", u"start_sec": 101.5, u"end_sec": 110.4}, {u"index": 13, u"page": 5, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"はは、び、びっくりですね。あー……、ゆ、優先で入れるチケットも、取れてもう一枚だと思います。", u"text_ko": u"하하, 까, 깜짝 놀랐어요. 아…… 우, 우선 입장 티켓도 더 뽑아 봤자 한 장 정도가 한계일 것 같아요.", u"start_sec": 110.4, u"end_sec": 120.7}, {u"index": 14, u"page": 6, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"アトラクションは、乗れてあと一つ、か。", u"text_ko": u"어트랙션은 더 타 봤자 하나뿐, 인가.", u"start_sec": 120.7, u"end_sec": 125.25}, {u"index": 15, u"page": 6, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"うちらは、戦争に負けてしまったんだねぇ。", u"text_ko": u"우리는 전쟁에서 패배해 버린 거구나~.", u"start_sec": 125.25, u"end_sec": 130.3}, {u"index": 16, u"page": 6, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"おおげさ。", u"text_ko": u"과장이 심하네.", u"start_sec": 130.3, u"end_sec": 133.4}, {u"index": 17, u"page": 6, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"で、でも遊園地っているだけで楽しいですよね。建物の雰囲気とか凝ってますし、童話の世界に来た気分に……", u"text_ko": u"그, 그래도 유원지는 와 있는 것만으로도 즐겁잖아요. 건물 분위기 같은 것도 공들여 꾸며져 있고, 동화 속 세계에 온 기분이……", u"start_sec": 133.4, u"end_sec": 142.15}, {u"index": 18, u"page": 6, u"speaker_jp": u"海晴", u"speaker_ko": u"미하루", u"text_jp": u"童話の世界の住人にしては、お客さんはいくぶん世俗的だけれど。もっとも日辻さんの言う通りだ。ぼくは凛火と遠出ができるだけでも楽しいよ。", u"text_ko": u"동화 속 세계의 주민치고는 손님들이 다소 세속적이긴 하지만. 그래도 히츠지 씨 말대로야. 난 린카와 멀리 나들이를 나온 것만으로도 즐거워.", u"start_sec": 142.15, u"end_sec": 152.75}, {u"index": 19, u"page": 6, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"そういえば、そもそも普通に並べばいいんじゃない？　そうしたらもっとアトラクションに乗れると思うんだけど。", u"text_ko": u"그러고 보니 애초에 그냥 평범하게 줄을 서면 되지 않아? 그러면 어트랙션을 더 많이 탈 수 있을 것 같은데.", u"start_sec": 152.75, u"end_sec": 161.4}, {u"index": 20, u"page": 6, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"りーたん、残念ながらその選択肢はないのだよ……", u"text_ko": u"리땅, 유감스럽게도 그런 선택지는 없단 말씀이지……", u"start_sec": 161.4, u"end_sec": 166.45}, {u"index": 21, u"page": 6, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"どうして？", u"text_ko": u"어째서?", u"start_sec": 166.45, u"end_sec": 169.35}, {u"index": 22, u"page": 6, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"せっかく来たのに、並ぶなんてもったいな～い！", u"text_ko": u"모처럼 놀러 왔는데 줄이나 서고 있으면 시간이 아깝잖아~!", u"start_sec": 169.35, u"end_sec": 174.75}, {u"index": 23, u"page": 6, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"はは、ははは……", u"text_ko": u"하하, 하하하……", u"start_sec": 174.75, u"end_sec": 177.9}, {u"index": 24, u"page": 6, u"speaker_jp": u"海晴", u"speaker_ko": u"미하루", u"text_jp": u"そうなると、ぼくたちもそろそろ次の行程に移らないと勿体無いのではないかい？", u"text_ko": u"그렇게 되면 우리도 슬슬 다음 일정으로 넘어가지 않으면 시간이 아깝지 않겠어?", u"start_sec": 177.9, u"end_sec": 183.9}, {u"index": 25, u"page": 6, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"その通り！　んじゃ、お土産やさんにいこ～。", u"text_ko": u"그 말씀대로! 그럼 기념품 가게로 가 보자~.", u"start_sec": 183.9, u"end_sec": 187.1}, {u"index": 26, u"page": 6, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『わたしたちは、アトラクションの列をパスできる優先チケットが使える時間になるまで、お土産ショップを見ることにしました』", u"text_ko": u"『저희는 어트랙션 대기열을 건너뛸 수 있는 우선 입장 티켓의 사용 시간이 될 때까지 기념품 숍을 구경하기로 했습니다』", u"start_sec": 187.1, u"end_sec": 203.8}, {u"index": 27, u"page": 6, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『この遊園地では、エリアごとに違ったお土産も置いてあるんです』", u"text_ko": u"『이 유원지에서는 구역마다 서로 다른 기념품을 팔고 있거든요』", u"start_sec": 203.8, u"end_sec": 207.7}, {u"index": 28, u"page": 6, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"ふむふむ。ふむふむ。", u"text_ko": u"흠흠. 흐음흠.", u"start_sec": 207.7, u"end_sec": 210.45}, {u"index": 29, u"page": 6, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"ここは……食器が中心だね。あ、これ可愛い。", u"text_ko": u"여기는…… 식기 위주네. 아, 이거 귀엽다.", u"start_sec": 210.45, u"end_sec": 219.3}, {u"index": 30, u"page": 6, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"キャラクターの足が、しゃもじスタンドになってるんですね。", u"text_ko": u"캐릭터 다리가 주걱 받침대로 되어 있네요.", u"start_sec": 219.3, u"end_sec": 225.95}, {u"index": 31, u"page": 6, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"へー、包丁セットまであるんだね。", u"text_ko": u"헤에, 식칼 세트까지 있네.", u"start_sec": 225.95, u"end_sec": 231.1}, {u"index": 32, u"page": 7, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"これを買えばうちも少しは料理ができるようになる気がする……", u"text_ko": u"이걸 사면 나도 요리를 조금쯤은 할 수 있게 될 것만 같은 기분이 들어……", u"start_sec": 231.1, u"end_sec": 236.9}, {u"index": 33, u"page": 7, u"speaker_jp": u"海晴", u"speaker_ko": u"미하루", u"text_jp": u"調理器具を買うなら、版権料ののったグッズではなく、同じ値段のもっと質のいいものを……", u"text_ko": u"조리 기구를 살 거면 판권료가 붙은 굿즈 말고, 같은 가격에 훨씬 품질 좋은 물건을……", u"start_sec": 236.9, u"end_sec": 244.65}, {u"index": 34, u"page": 7, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"みみ、未島先輩っ、せめて毒舌は外に出てからお願いします", u"text_ko": u"미, 미, 미시마 선배! 독설은 적어도 가게 밖에 나가서 해 주세요.", u"start_sec": 244.65, u"end_sec": 249.35}, {u"index": 35, u"page": 7, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"うちは、おばあちゃんが揃えてるから、今さら買うものもないかなぁ。あ、でもふりかけとかもあるんだ。", u"text_ko": u"우리 집은 할머니가 다 갖춰 놓으셔서 새삼 살 만한 건 없으려나. 아, 그래도 후리카케 같은 것도 있네.", u"start_sec": 249.35, u"end_sec": 260.4}, {u"index": 36, u"page": 7, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"これは、ちょっと迷うかも。", u"text_ko": u"이건 살짝 고민되는데.", u"start_sec": 260.4, u"end_sec": 262.8}, {u"index": 37, u"page": 7, u"speaker_jp": u"海晴", u"speaker_ko": u"미하루", u"text_jp": u"のりがキャラクターの形にカットされているんだね。これは最近流行りの技術で、メーカーも営業に力を入れている。", u"text_ko": u"김이 캐릭터 모양으로 재단되어 있네. 이건 요즘 유행하는 기술이라 제조사에서도 영업에 공을 들이고 있지.", u"start_sec": 262.8, u"end_sec": 272.7}, {u"index": 38, u"page": 7, u"speaker_jp": u"海晴", u"speaker_ko": u"미하루", u"text_jp": u"さすが凛火。目の付け所が違うね。", u"text_ko": u"역시 린카야. 눈여겨보는 포인트가 남다르네.", u"start_sec": 272.7, u"end_sec": 276.0}, {u"index": 39, u"page": 7, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"はは……ソウデスネ。", u"text_ko": u"하하…… 그, 그렇네요.", u"start_sec": 276.0, u"end_sec": 279.2}, {u"index": 40, u"page": 7, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"決まらない、決まらないよ、りーたん……。", u"text_ko": u"못 고르겠어, 도저히 못 고르겠어, 리땅…….", u"start_sec": 279.2, u"end_sec": 286.1}, {u"index": 41, u"page": 7, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"別に、今すぐ決めなくてもいいと思うよ。他の店も回ってもここの商品が欲しければ、戻って来ればいいし。", u"text_ko": u"딱히 지금 당장 고르지 않아도 될 것 같은데. 다른 가게도 둘러보고 나서 여기 상품이 갖고 싶으면 다시 돌아오면 되잖아.", u"start_sec": 286.1, u"end_sec": 294.65}, {u"index": 42, u"page": 7, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"違うのだよりーたん。お土産は一期一会。同じ店に戻ってくるのはルール違反だからこそ、迷ってるんだよぅ。", u"text_ko": u"그게 아니라니까, 리땅. 기념품과의 만남은 일기일회. 같은 가게에 다시 돌아오는 건 규칙 위반이니까 이렇게 고민하는 거라구.", u"start_sec": 294.65, u"end_sec": 303.75}, {u"index": 43, u"page": 7, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"……ご自由に。でも、あんまり長居もできないよ？　そろそろアトラクションの時間だからさ。", u"text_ko": u"……마음대로 해. 그래도 너무 오래 머물지는 못해? 슬슬 어트랙션 타러 갈 시간이니까.", u"start_sec": 303.75, u"end_sec": 310.65}, {u"index": 44, u"page": 7, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"あ、じゃあわたし、家族にこのしゃもじスタンドを買って行ってもいいですか？　お母さん、ここのキャラクター好きだし、これならかさばりませんし。", u"text_ko": u"아, 그럼 저 가족들한테 줄 선물로 이 주걱 받침대 사 가도 될까요? 어머니가 여기 캐릭터를 좋아하시기도 하고, 이건 부피도 크지 않으니까요.", u"start_sec": 310.65, u"end_sec": 324.3}, {u"index": 45, u"page": 7, u"speaker_jp": u"海晴", u"speaker_ko": u"미하루", u"text_jp": u"なら、真央は日辻さんの買い物が終わるまで迷っていればいいだろう？", u"text_ko": u"그럼 마오는 히츠지 씨가 계산을 마칠 때까지 고민하면 되지 않겠어?", u"start_sec": 324.3, u"end_sec": 327.8}, {u"index": 46, u"page": 7, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"むむむ、それは名案。", u"text_ko": u"음음음, 그거 명안인데.", u"start_sec": 327.8, u"end_sec": 331.0}, {u"index": 47, u"page": 8, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『結局、真央先輩はここでは何も買わずにお店を出ました』", u"text_ko": u"『결국 마오 선배는 여기서는 아무것도 사지 않고 가게를 나왔습니다』", u"start_sec": 331.0, u"end_sec": 337.7}, {u"index": 48, u"page": 8, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『アトラクションの優先チケットが使えるのは13時からの一時間なのですが、そのぎりぎりになってしまい、早歩きで向かいました』", u"text_ko": u"『어트랙션 우선 입장 티켓을 쓸 수 있는 시간은 13시부터 한 시간 동안인데, 시간이 아슬아슬해져서 빠른 걸음으로 향했습니다』", u"start_sec": 337.7, u"end_sec": 348.9}, {u"index": 49, u"page": 8, u"speaker_jp": u"海晴", u"speaker_ko": u"미하루", u"text_jp": u"フリーフォールというのは、ライド型のアトラクションだね。ライドが上昇し、一定の高さで停止。そこから一気に垂直落下するアトラクション……まあ、ぼくは乗ったことがないのだけど。", u"text_ko": u"프리폴이라는 건 라이드형 어트랙션이네. 기구가 상승해서 일정 높이에서 정지한 뒤, 거기서 단숨에 수직 낙하하는 어트랙션…… 뭐, 난 타 본 적이 없지만.", u"start_sec": 348.9, u"end_sec": 367.6}, {u"index": 50, u"page": 8, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"ここのフリーフォールは……火事のビルから脱出するために清掃用のゴンドラを使って飛び降りる、という設定なんですね！", u"text_ko": u"여기 프리폴은…… 불이 난 빌딩에서 탈출하기 위해 청소용 곤돌라를 타고 뛰어내린다는 설정이네요!", u"start_sec": 367.6, u"end_sec": 378.1}, {u"index": 51, u"page": 8, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"ふぅん。設定とか、あるんだね。確かにこのアトラクションの上の方、燃えてる？", u"text_ko": u"흐응. 그런 설정 같은 것도 있구나. 확실히 이 어트랙션 위쪽, 불타고 있는 것처럼 보이네?", u"start_sec": 378.1, u"end_sec": 386.0}, {u"index": 52, u"page": 8, u"speaker_jp": u"海晴", u"speaker_ko": u"미하루", u"text_jp": u"あれは、LEDをうまく使ったものだね。この距離からだと、本物の炎のように見えなくもない。", u"text_ko": u"저건 LED를 교묘하게 활용한 연출이네. 이 거리에서 보면 진짜 불꽃처럼 보이기도 하고.", u"start_sec": 386.0, u"end_sec": 393.7}, {u"index": 53, u"page": 8, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"あ、うちらの番だよー。", u"text_ko": u"아, 우리 차례야~.", u"start_sec": 393.7, u"end_sec": 398.05}, {u"index": 54, u"page": 8, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"これは、４人が並べるんだね。どうする？", u"text_ko": u"이거 네 명이 나란히 앉는 구조네. 어떻게 앉을까?", u"start_sec": 398.05, u"end_sec": 402.1}, {u"index": 55, u"page": 8, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"うちは一番スリリングな真ん中のどっちかかなー。", u"text_ko": u"난 가장 스릴 넘치는 가운데 두 자리 중 하나려나~.", u"start_sec": 402.1, u"end_sec": 406.55}, {u"index": 56, u"page": 8, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"私、まだ怖いから端がいいかも。掴めるとこ、多い気がするし。", u"text_ko": u"난 아직 좀 무서우니까 끝자리가 좋겠어. 붙잡을 데가 더 많은 것 같기도 하고.", u"start_sec": 406.55, u"end_sec": 413.55}, {u"index": 57, u"page": 8, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"未島先輩、真央先輩と凛火先輩の間にしますか？", u"text_ko": u"미시마 선배, 마오 선배랑 린카 선배 사이에 앉으실래요?", u"start_sec": 413.55, u"end_sec": 417.7}, {u"index": 58, u"page": 8, u"speaker_jp": u"海晴", u"speaker_ko": u"미하루", u"text_jp": u"……いや、ぼくも端になろう。", u"text_ko": u"……아니, 나도 끝자리로 할게.", u"start_sec": 417.7, u"end_sec": 421.5}, {u"index": 59, u"page": 8, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"んじゃ、りーたん、なおりん、うち、みはるんの順番だねぇ。", u"text_ko": u"그럼 리땅, 나오링, 나, 미하룽 순서로 앉으면 되겠네~.", u"start_sec": 421.5, u"end_sec": 429.35}, {u"index": 60, u"page": 8, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『未島先輩は絶叫マシンに乗ったことがないみたいです』", u"text_ko": u"『미시마 선배는 절규 머신을 타 본 적이 없는 모양입니다』", u"start_sec": 429.35, u"end_sec": 436.4}, {u"index": 61, u"page": 8, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『もっともマシンは初心者かどうかなんて関係なく、無慈悲に上昇していきます』", u"text_ko": u"『물론 머신은 초보자인지 아닌지 따위는 아랑곳하지 않고 무자비하게 올라갑니다』", u"start_sec": 436.4, u"end_sec": 442.65}, {u"index": 62, u"page": 9, u"speaker_jp": u"海晴", u"speaker_ko": u"미하루", u"text_jp": u"思ったより、高くまで上がるんだね。", u"text_ko": u"생각보다 꽤 높은 곳까지 올라가네.", u"start_sec": 442.65, u"end_sec": 448.35}, {u"index": 63, u"page": 9, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"怖かったら、下を見ない方がいいよぅ、みはるん。", u"text_ko": u"무서우면 아래는 안 보는 게 좋을걸~, 미하룽.", u"start_sec": 448.35, u"end_sec": 452.4}, {u"index": 64, u"page": 9, u"speaker_jp": u"海晴", u"speaker_ko": u"미하루", u"text_jp": u"こ、怖くなんてないさ。ただ、普段こんな高さまで上がることはないだろう？　展望台だって、室内だ。今のように風にさらされているわけではないし、それに……。", u"text_ko": u"무, 무섭긴 뭐가 무서워. 다만 평소엔 이런 높이까지 올라올 일이 없잖아? 전망대만 해도 실내니까 지금처럼 바람을 고스란히 맞지는 않고, 게다가…….", u"start_sec": 452.4, u"end_sec": 469.05}, {u"index": 65, u"page": 9, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"海晴、早口になってるよ。", u"text_ko": u"미하루, 말이 빨라지고 있어.", u"start_sec": 469.05, u"end_sec": 471.75}, {u"index": 66, u"page": 9, u"speaker_jp": u"海晴", u"speaker_ko": u"미하루", u"text_jp": u"……ううっ。", u"text_ko": u"……으으읏.", u"start_sec": 471.75, u"end_sec": 474.55}, {u"index": 67, u"page": 9, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"わひゃっ、止まりました。", u"text_ko": u"와햐앗, 멈췄어요.", u"start_sec": 474.55, u"end_sec": 479.4}, {u"index": 68, u"page": 9, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"落ちるよー。", u"text_ko": u"떨어진다~.", u"start_sec": 479.4, u"end_sec": 480.55}, {u"index": 69, u"page": 9, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"ちょっと、喋ってると舌噛む……うわっ、んんー！", u"text_ko": u"잠깐, 말하다간 혀 깨물…… 우왓, 으으응!", u"start_sec": 480.55, u"end_sec": 487.45}, {u"index": 70, u"page": 9, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"ぎゃー！", u"text_ko": u"갸아아!", u"start_sec": 487.45, u"end_sec": 488.9}, {u"index": 71, u"page": 9, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"きゃー！", u"text_ko": u"꺄아아!", u"start_sec": 488.9, u"end_sec": 489.9}, {u"index": 72, u"page": 9, u"speaker_jp": u"海晴", u"speaker_ko": u"미하루", u"text_jp": u"大丈夫大丈夫大丈夫大丈夫……", u"text_ko": u"괜찮아, 괜찮아, 괜찮아, 괜찮아……", u"start_sec": 489.9, u"end_sec": 493.9}, {u"index": 73, u"page": 9, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"……みはるんの方が恐いよね――ってまだ上がるじゃーん！", u"text_ko": u"……미하룽이 더 무섭거든―― 이 아니라, 또 올라가잖아!", u"start_sec": 493.9, u"end_sec": 498.4}, {u"index": 74, u"page": 9, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"ははは、すごいね！", u"text_ko": u"하하하, 엄청나네!", u"start_sec": 498.4, u"end_sec": 501.7}, {u"index": 75, u"page": 9, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"何かりーたんの方がやばいよ！", u"text_ko": u"어째 리땅이 더 위험해 보여!", u"start_sec": 501.7, u"end_sec": 505.9}, {u"index": 76, u"page": 9, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『そして、ライドは何往復かした後、ゆっくりと元の位置に戻りました』", u"text_ko": u"『그렇게 기구는 몇 차례 오르내린 뒤, 천천히 원래 위치로 돌아왔습니다』", u"start_sec": 505.9, u"end_sec": 511.9}, {u"index": 77, u"page": 9, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"……中々スリルがあって楽しかったね。小刻みに３往復もしたのは驚いたけど。", u"text_ko": u"……꽤 스릴 있고 재밌었네. 잘게 세 번이나 왕복한 건 놀랐지만.", u"start_sec": 511.9, u"end_sec": 517.4}, {u"index": 78, u"page": 9, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"は、はい！", u"text_ko": u"네, 네!", u"start_sec": 517.4, u"end_sec": 520.25}, {u"index": 79, u"page": 9, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"なおりんはこういうの苦手かと思ったけど、意外だよー。", u"text_ko": u"나오링은 이런 거 못 탈 줄 알았는데 의외네~.", u"start_sec": 520.25, u"end_sec": 525.9}, {u"index": 80, u"page": 9, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"こ、これもそうですけれど、わたし、ジェットコースターみたいなマシンも好きなんです。", u"text_ko": u"이, 이것도 그렇지만, 저 롤러코스터 같은 머신도 좋아하거든요.", u"start_sec": 525.9, u"end_sec": 534.35}, {u"index": 81, u"page": 10, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"なおりん、辛いもの好きでしょ？", u"text_ko": u"나오링, 매운 음식 좋아하지?", u"start_sec": 534.35, u"end_sec": 538.55}, {u"index": 82, u"page": 10, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"は、はい。どうして分かったんですか？", u"text_ko": u"네, 네. 어떻게 아셨어요?", u"start_sec": 538.55, u"end_sec": 541.4}, {u"index": 83, u"page": 10, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"真央様だからねぇ。", u"text_ko": u"이 마오 님이시니까~.", u"start_sec": 541.4, u"end_sec": 544.95}, {u"index": 84, u"page": 10, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"私も気になるんだけど。", u"text_ko": u"나도 궁금한데.", u"start_sec": 544.95, u"end_sec": 547.45}, {u"index": 85, u"page": 10, u"speaker_jp": u"海晴", u"speaker_ko": u"미하루", u"text_jp": u"ま、待ってくれ。ぼくを置いて先に……。", u"text_ko": u"기, 기다려 줘. 날 두고 먼저 가다니…….", u"start_sec": 547.45, u"end_sec": 551.25}, {u"index": 86, u"page": 10, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"海晴！", u"text_ko": u"미하루!", u"start_sec": 551.25, u"end_sec": 553.75}, {u"index": 87, u"page": 10, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"あー、みはるんはなおりんと正反対みたいだねぇ。落ちてる時もずっとうちにつかまってたし。", u"text_ko": u"아~, 미하룽은 나오링이랑 정반대인 모양이네. 떨어질 때도 내내 나한테 매달려 있었고.", u"start_sec": 553.75, u"end_sec": 562.35}, {u"index": 88, u"page": 10, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"あわわ、すっかり足が震えちゃってます……！", u"text_ko": u"아와와, 다리가 후들후들 떨리고 있어요……!", u"start_sec": 562.35, u"end_sec": 567.0}, {u"index": 89, u"page": 10, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"大丈夫？", u"text_ko": u"괜찮아?", u"start_sec": 567.0, u"end_sec": 569.7}, {u"index": 90, u"page": 10, u"speaker_jp": u"海晴", u"speaker_ko": u"미하루", u"text_jp": u"少しだけ、休んでもいいかい？", u"text_ko": u"조금만 쉬었다 가도 될까?", u"start_sec": 569.7, u"end_sec": 573.8}, {u"index": 91, u"page": 10, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"りょうかーい。んじゃ、なおりんとりーたんは別のアトラクションの優先チケットを取って来てもらっていい？", u"text_ko": u"라저~! 그럼 나오링이랑 리땅은 다른 어트랙션 우선 입장 티켓 좀 뽑아 와 줄래?", u"start_sec": 573.8, u"end_sec": 582.85}, {u"index": 92, u"page": 10, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"うん、分かった。ついでに何か飲み物も買ってくるね。", u"text_ko": u"응, 알았어. 가는 김에 마실 것도 좀 사 올게.", u"start_sec": 582.85, u"end_sec": 587.35}, {u"index": 93, u"page": 10, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『ライドが上昇している時に薄々感じてましたが、未島先輩は絶叫マシンが苦手だったようです』", u"text_ko": u"『기구가 올라갈 때부터 어렴풋이 느끼긴 했지만, 미시마 선배는 절규 머신에 약한 모양입니다』", u"start_sec": 587.35, u"end_sec": 597.55}, {u"index": 94, u"page": 10, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『この後、私は凛火先輩とパークを歩きながら発券機へ向かいます』", u"text_ko": u"『그 뒤, 저는 린카 선배와 파크 안을 걸으며 발권기로 향했습니다』", u"start_sec": 597.55, u"end_sec": 603.8}, {u"index": 95, u"page": 10, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"あ、真央から連絡だ。ぼくは気にせず絶叫マシンのアトラクションをとってくれ、だってぇって書いてる。", u"text_ko": u"아, 마오한테서 연락 왔다. 난 신경 쓰지 말고 절규 머신 어트랙션으로 뽑아 달라는데~라고 적혀 있네.", u"start_sec": 603.8, u"end_sec": 615.65}, {u"index": 96, u"page": 10, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"だ、大丈夫なんでしょうか？", u"text_ko": u"괘, 괜찮으실까요?", u"start_sec": 615.65, u"end_sec": 620.2}, {u"index": 97, u"page": 10, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"……はは、たぶん駄目だよ。でも私たちがせっかく来たのにアトラクションに乗れないのも悪いからって気を遣ってくれてる。", u"text_ko": u"……하하, 아마 무리일걸. 그래도 우리가 모처럼 놀러 왔는데 어트랙션을 못 타면 미안하니까 배려해 주는 거지.", u"start_sec": 620.2, u"end_sec": 630.4}, {u"index": 98, u"page": 10, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"未島先輩のこと、よく分かってるんですね。", u"text_ko": u"미시마 선배에 대해 정말 잘 알고 계시네요.", u"start_sec": 630.4, u"end_sec": 637.45}, {u"index": 99, u"page": 11, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"そうかな？　友達だしね。", u"text_ko": u"그런가? 친구니까.", u"start_sec": 637.45, u"end_sec": 641.15}, {u"index": 100, u"page": 11, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"ここで絶叫マシンのチケットを取らない方が海晴に悪いから、好意に甘えてジェットコースターのやつ、とろっか。", u"text_ko": u"여기서 절규 머신 티켓을 안 뽑는 게 도리어 미하루한테 미안할 테니, 호의에 기대서 롤러코스터 티켓으로 뽑을까.", u"start_sec": 641.15, u"end_sec": 651.05}, {u"index": 101, u"page": 11, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"わ、分かりました。なんだか、いいですね、先輩たちって。", u"text_ko": u"아, 알겠습니다. 왠지 참 보기 좋네요, 선배들은.", u"start_sec": 651.05, u"end_sec": 658.4}, {u"index": 102, u"page": 11, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"ん？", u"text_ko": u"응?", u"start_sec": 658.4, u"end_sec": 661.1}, {u"index": 103, u"page": 11, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"す、すみません、変なこと言ってしまって。", u"text_ko": u"죄, 죄송해요, 이상한 말을 해 버려서.", u"start_sec": 661.1, u"end_sec": 666.15}, {u"index": 104, u"page": 11, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"何謝ってんの、もう。あ、これなら夜のパレードにぎりぎり間に合うね。", u"text_ko": u"뭘 사과하고 그래, 참. 아, 이 시간대면 밤 퍼레이드에 아슬아슬하게 맞출 수 있겠네.", u"start_sec": 666.15, u"end_sec": 672.85}, {u"index": 105, u"page": 11, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"は、はい、そうですね！　じゃあこれで発券して……と……。", u"text_ko": u"네, 네, 그렇네요! 그럼 이걸로 발권하고…… 자…….", u"start_sec": 672.85, u"end_sec": 681.55}, {u"index": 106, u"page": 11, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『その後、真央先輩と未島先輩と合流したわたしたちは、お土産屋さんをいくつか回ってチケットが使える時間を待っていました』", u"text_ko": u"『그 뒤, 마오 선배와 미시마 선배와 합류한 저희는 기념품 가게를 몇 군데 돌아보며 티켓을 쓸 수 있는 시간을 기다렸습니다』", u"start_sec": 681.55, u"end_sec": 695.4}, {u"index": 107, u"page": 11, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『ジェットコースターに乗る頃には、日は落ちていました。イルミネーションで彩られたパークの夜景はとても綺麗で、夜は夜ならではの楽しさがありました』", u"text_ko": u"『롤러코스터를 탈 무렵에는 해가 저물어 있었습니다. 일루미네이션으로 수놓아진 파크의 야경은 무척 아름다워서, 밤에는 또 밤만의 즐거움이 있었습니다』", u"start_sec": 695.4, u"end_sec": 709.15}, {u"index": 108, u"page": 11, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『ちなみに凛火先輩の隣がわたし、未島先輩の隣は真央先輩でした。もちろん、わたしたちが前です』", u"text_ko": u"『참고로 린카 선배 옆자리에는 제가, 미시마 선배 옆자리에는 마오 선배가 앉았습니다. 물론 저희 쪽이 앞자리였고요』", u"start_sec": 709.15, u"end_sec": 718.6}, {u"index": 109, u"page": 11, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『わたしも学校に友達はできましたけど、せんぱいたちの関係は、ちょっと違って、ちょっと羨ましいかなって、思いました』", u"text_ko": u"『저도 학교에서 친구가 생기긴 했지만, 선배들의 관계는 조금 남달라서 살짝 부럽다는 생각이 들었습니다』", u"start_sec": 718.6, u"end_sec": 731.5}, {u"index": 110, u"page": 11, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『だからこそ、未島先輩の気持ちを知ってしまっているがゆえに、ちょっとだけ切なくもなり……』", u"text_ko": u"『그렇기에 미시마 선배의 마음을 알고 있는 저로서는, 조금 애틋한 기분이 들기도 했고……』", u"start_sec": 731.5, u"end_sec": 743.35}, {u"index": 111, u"page": 11, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『さて、その後、閉園間際に行われる夜のパレードまでしばらく時間が開いてしまいました』", u"text_ko": u"『자, 그 뒤 폐장 직전에 열리는 밤 퍼레이드까지 시간이 조금 비어 버렸습니다』", u"start_sec": 743.35, u"end_sec": 750.8}, {u"index": 112, u"page": 11, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『未島先輩はマシンで負ったダメージ……を回復させるためにベンチで休んでいて、今度は凛火先輩が付き添いです』", u"text_ko": u"『미시마 선배는 머신에서 입은 데미지……를 회복하기 위해 벤치에서 쉬고 계셨고, 이번에는 린카 선배가 곁을 지켰습니다』", u"start_sec": 750.8, u"end_sec": 765.7}, {u"index": 113, u"page": 12, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『真央先輩が、買い忘れたお土産があると、わたしを誘ったからです』", u"text_ko": u"『마오 선배가 깜빡하고 못 산 기념품이 있다며 저를 불렀기 때문입니다』", u"start_sec": 765.7, u"end_sec": 774.05}, {u"index": 114, u"page": 12, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『言葉通りの意味ではないことを、わたしはもちろん分かっていました』", u"text_ko": u"『그게 말 그대로의 뜻이 아니라는 것쯤은, 물론 저도 알고 있었습니다』", u"start_sec": 774.05, u"end_sec": 783.4}, {u"index": 115, u"page": 12, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"いやー、楽しいねぇ。この混雑で一時はどうなることかと思ったけど。", u"text_ko": u"이야~, 정말 재밌네. 이렇게 사람이 많아서 한때는 어쩌나 싶었는데.", u"start_sec": 783.4, u"end_sec": 791.35}, {u"index": 116, u"page": 12, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"はい！　……でも、わたし、本当に来ちゃってもよかったんですか？", u"text_ko": u"네! ……그런데 저, 정말로 따라와도 괜찮았던 걸까요?", u"start_sec": 791.35, u"end_sec": 799.85}, {u"index": 117, u"page": 12, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"まだそんなこと言ってるのぉ？　なおりん、楽しくなかった？", u"text_ko": u"아직도 그런 소리를 하는 거야~? 나오링, 재미없었어?", u"start_sec": 799.85, u"end_sec": 805.4}, {u"index": 118, u"page": 12, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"い、いえ。ほんとにほんとに、楽しかった、です。でも、えっと、その……。", u"text_ko": u"아, 아뇨. 정말로, 정말로 즐거웠어요. 하지만, 저기, 그게…….", u"start_sec": 805.4, u"end_sec": 816.1}, {u"index": 119, u"page": 12, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"みはるんのことなら、気にしなくていーよ。", u"text_ko": u"미하룽 일이라면 신경 안 써도 돼~.", u"start_sec": 816.1, u"end_sec": 819.85}, {u"index": 120, u"page": 12, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"あっ……", u"text_ko": u"앗……", u"start_sec": 819.85, u"end_sec": 822.4}, {u"index": 121, u"page": 12, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"みはるんが進もうとしてる道はさ、近道なんてないと思うんだよねぇ。", u"text_ko": u"미하룽이 나아가려는 길에는 말이지, 지름길 같은 건 없다고 생각하거든~.", u"start_sec": 822.4, u"end_sec": 827.55}, {u"index": 122, u"page": 12, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"それに、今のみはるんじゃ、みはるんの行きたい場所にはいけない気がするし。", u"text_ko": u"게다가 지금의 미하룽으로는, 미하룽이 가고 싶어 하는 곳에 닿을 수 없을 것 같기도 하고.", u"start_sec": 827.55, u"end_sec": 835.8}, {u"index": 123, u"page": 12, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"な、ならどうして……今、二人きりにしたんですか？", u"text_ko": u"그, 그럼 어째서…… 지금 두 분만 남겨 두신 건가요?", u"start_sec": 835.8, u"end_sec": 842.75}, {u"index": 124, u"page": 12, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"……別にぃ。うちがそこまで考えてると思う？", u"text_ko": u"……별로어. 내가 그렇게까지 깊이 생각했을 것 같아?", u"start_sec": 842.75, u"end_sec": 847.35}, {u"index": 125, u"page": 12, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"思います。", u"text_ko": u"그럴 것 같아요.", u"start_sec": 847.35, u"end_sec": 850.55}, {u"index": 126, u"page": 12, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"う……。まあいいじゃん。うち、どちらかと言えば応援してる方だし。", u"text_ko": u"으…… 뭐 어때. 난 굳이 따지자면 응원하는 쪽이기도 하고.", u"start_sec": 850.55, u"end_sec": 857.85}, {u"index": 127, u"page": 12, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"みはるんってこういう時意外と慎重だから、弾みで～なんてないと思うしぃ。", u"text_ko": u"미하룽은 이럴 때 의외로 신중해서, 분위기에 휩쓸려서~ 같은 일은 없을 것 같고 말이지.", u"start_sec": 857.85, u"end_sec": 863.75}, {u"index": 128, u"page": 12, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"ま、買い忘れのお土産があったってのも嘘じゃないよー。", u"text_ko": u"뭐, 깜빡하고 못 산 기념품이 있다는 것도 거짓말은 아니야~.", u"start_sec": 863.75, u"end_sec": 869.95}, {u"index": 129, u"page": 13, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"……何を買い忘れたんですか？", u"text_ko": u"……뭘 깜빡하셨는데요?", u"start_sec": 869.95, u"end_sec": 873.25}, {u"index": 130, u"page": 13, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"ま、それはそれとして……あ、こういう名前入りのグラス憧れるねぇ。みはるんにも教えてあげよ。", u"text_ko": u"뭐, 그건 그렇다 치고…… 아, 이렇게 이름 새겨 주는 유리잔 참 로망이지 않니~. 미하룽한테도 알려 줘야지.", u"start_sec": 873.25, u"end_sec": 882.45}, {u"index": 131, u"page": 13, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"もうっ、いいです。わたしも、他にいいお土産ないか探しますっ。", u"text_ko": u"참, 됐어요. 저도 다른 괜찮은 기념품이 없는지 찾아볼래요!", u"start_sec": 882.45, u"end_sec": 890.0}, {u"index": 132, u"page": 13, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"真央先輩は真央先輩で楽しんでるって分かったから、安心しましたしねっ。", u"text_ko": u"마오 선배도 마오 선배 나름대로 즐기고 계신다는 걸 알았으니 안심도 됐고요!", u"start_sec": 890.0, u"end_sec": 895.45}, {u"index": 133, u"page": 13, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"もち！うちはいっつも、楽しいよ。だって楽しいことしかしないからねぇ。", u"text_ko": u"당연하지! 난 언제나 즐거워. 왜냐하면 즐거운 일밖에 안 하니까~.", u"start_sec": 895.45, u"end_sec": 903.5}, {u"index": 134, u"page": 13, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『真央先輩とお土産を見ていて、わたしは追加で綺麗なガラスの置物を買っちゃいました』", u"text_ko": u"『마오 선배와 기념품을 구경하다가, 저는 추가로 예쁜 유리 장식품을 하나 더 사고 말았습니다』", u"start_sec": 903.5, u"end_sec": 910.4}, {u"index": 135, u"page": 13, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『星屑が凝縮されたような、ガラスのドームです。光の当たり方によって、赤や黄色、緑や青と様々な色を反射します』", u"text_ko": u"『별가루가 응축된 것 같은 유리 돔입니다. 빛이 비치는 각도에 따라 빨간색이나 노란색, 초록색이나 파란색 등 다양한 빛깔을 반사하죠』", u"start_sec": 910.4, u"end_sec": 923.65}, {u"index": 136, u"page": 13, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『お土産を見ていると、いつの間にかパレードが始まってしまいました。わたしたちは急いでお店を出て、パレードの見える場所まで移動しました』", u"text_ko": u"『기념품을 구경하다 보니 어느새 퍼레이드가 시작되어 버렸습니다. 저희는 서둘러 가게를 나와 퍼레이드가 보이는 장소까지 이동했습니다』", u"start_sec": 923.65, u"end_sec": 938.4}, {u"index": 137, u"page": 13, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"うむ！　やっぱりこれを見ないと、満喫したとは言えないよねぇ。", u"text_ko": u"음! 역시 이걸 안 보고서는 유원지를 만끽했다고 할 수 없지~.", u"start_sec": 938.4, u"end_sec": 946.85}, {u"index": 138, u"page": 13, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"へへ、実はわたし、初めてなんです。子供の頃って、家族で来てももっと早く帰ってましたから。", u"text_ko": u"헤헤, 사실 저 밤 퍼레이드는 처음이에요. 어릴 때는 가족이랑 와도 훨씬 일찍 집에 돌아가곤 했거든요.", u"start_sec": 946.85, u"end_sec": 955.25}, {u"index": 139, u"page": 13, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"そっかー。うちも小さい頃はそうだったなぁ。", u"text_ko": u"그렇구나~. 나도 어릴 땐 그랬지.", u"start_sec": 955.25, u"end_sec": 960.55}, {u"index": 140, u"page": 13, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"ほんとに、きれい……。", u"text_ko": u"정말로, 예쁘네요…….", u"start_sec": 960.55, u"end_sec": 963.7}, {u"index": 141, u"page": 13, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"わたし、せんぱいたちに会えてよかったです。きっとそうじゃなかったら、本を読んで勉強して、高校生活が終わってました。", u"text_ko": u"저, 선배들을 만나서 정말 다행이에요. 분명 그렇지 않았다면 책만 읽고 공부만 하다가 고등학교 생활이 끝났을 거예요.", u"start_sec": 963.7, u"end_sec": 977.85}, {u"index": 142, u"page": 13, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"おおげさだねぇ。でも、うちもなおりんに会えてよかったよ。", u"text_ko": u"과장이 심하네~. 그래도 나도 나오링을 만나서 다행이야.", u"start_sec": 977.85, u"end_sec": 985.1}, {u"index": 143, u"page": 13, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"また……こうして楽しい時間を過ごしたいです。きっと、できますよね。", u"text_ko": u"또…… 이렇게 즐거운 시간을 보내고 싶어요. 분명 그럴 수 있겠죠?", u"start_sec": 985.1, u"end_sec": 995.1}, {u"index": 144, u"page": 14, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"にはははは。そーんな心配ご無用だよ。うちらには、ね。", u"text_ko": u"니하하하하. 그~런 걱정은 붙들어 매시라지. 우리한테는 말이야.", u"start_sec": 995.1, u"end_sec": 1000.85}, {u"index": 145, u"page": 14, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"は、はい。すみません。夜の遊園地って賑やかで綺麗なんですけど、ちょっとだけ、寂しくなっちゃって。", u"text_ko": u"네, 네. 죄송해요. 밤의 유원지는 시끌벅적하고 예쁘지만, 왠지 조금 쓸쓸한 기분이 들어서요.", u"start_sec": 1000.85, u"end_sec": 1011.9}, {u"index": 146, u"page": 14, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"夢が覚めてしまいそう、っていうか。", u"text_ko": u"마치 꿈에서 깨어나 버릴 것만 같달까요.", u"start_sec": 1011.9, u"end_sec": 1017.15}, {u"index": 147, u"page": 14, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"変なことを言うねぇ、なおりん。", u"text_ko": u"이상한 소리를 다 하네~, 나오링.", u"start_sec": 1017.15, u"end_sec": 1021.2}, {u"index": 148, u"page": 14, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"ずーーーっと、現実だよ。夢みたいな時間でもさ、うちらは間違いなく、そこにいるんだからねぇ。", u"text_ko": u"계~~~속 현실이야. 아무리 꿈같은 시간이라도 말이지, 우리는 틀림없이 그 자리에 있으니까~.", u"start_sec": 1021.2, u"end_sec": 1031.0}, {u"index": 149, u"page": 14, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"……はい。ありがとう、ございます。", u"text_ko": u"……네. 감사, 합니다.", u"start_sec": 1031.0, u"end_sec": 1037.1}, {u"index": 150, u"page": 14, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"よーし。パレードが終わったら、りーたんたちと合流しようねぇ。", u"text_ko": u"좋~아. 퍼레이드 끝나면 리땅네랑 합류하자~.", u"start_sec": 1037.1, u"end_sec": 1042.1}, {u"index": 151, u"page": 14, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『真央先輩の言葉で、私は元気が出ました』", u"text_ko": u"『마오 선배의 말 덕분에 저는 기운이 났습니다』", u"start_sec": 1042.1, u"end_sec": 1052.85}, {u"index": 152, u"page": 14, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『最近変な夢をよく見ていて、ちょっとだけ、不安な気持ちになっていたから』", u"text_ko": u"『요즘 이상한 꿈을 자주 꾸는 바람에 조금 불안한 기분이 들었거든요』", u"start_sec": 1052.85, u"end_sec": 1060.4}, {u"index": 153, u"page": 14, u"speaker_jp": u"海晴", u"speaker_ko": u"미하루", u"text_jp": u"いいお土産は買えたかい？", u"text_ko": u"좋은 기념품은 샀어?", u"start_sec": 1060.4, u"end_sec": 1063.85}, {u"index": 154, u"page": 14, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"もち！", u"text_ko": u"당연하지!", u"start_sec": 1063.85, u"end_sec": 1066.6}, {u"index": 155, u"page": 14, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"え、えっと……もう少しで閉園時間ですけど、どうしますか？", u"text_ko": u"저, 저기…… 이제 곧 폐장 시간인데 어떻게 할까요?", u"start_sec": 1066.6, u"end_sec": 1073.25}, {u"index": 156, u"page": 14, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"ってことはまだ少し時間があるんだ。もうちょっと、歩こうか。ぎりぎりまで空いているお店もあるかもしれないし。", u"text_ko": u"그 말은 아직 시간이 조금 남았다는 거네. 조금만 더 걸을까. 폐장 직전까지 문 여는 가게가 있을지도 모르고.", u"start_sec": 1073.25, u"end_sec": 1082.85}, {u"index": 157, u"page": 14, u"speaker_jp": u"海晴", u"speaker_ko": u"미하루", u"text_jp": u"――ああ。夢が覚めるには、まだ早いからね。", u"text_ko": u"――그래. 꿈에서 깨어나기엔 아직 이르니까 말이야.", u"start_sec": 1082.85, u"end_sec": 1087.8}, {u"index": 158, u"page": 14, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"だから現実だよぉ。", u"text_ko": u"그러니까 현실이라니까~.", u"start_sec": 1087.8, u"end_sec": 1091.2}, {u"index": 159, u"page": 14, u"speaker_jp": u"海晴", u"speaker_ko": u"미하루", u"text_jp": u"何の話だい？", u"text_ko": u"무슨 이야기야?", u"start_sec": 1091.2, u"end_sec": 1093.05}, {u"index": 160, u"page": 14, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"こっちの話！", u"text_ko": u"우리끼리 한 이야기!", u"start_sec": 1093.05, u"end_sec": 1095.3}, {u"index": 161, u"page": 14, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"はは……。", u"text_ko": u"하하…….", u"start_sec": 1095.3, u"end_sec": 1097.8}, {u"index": 162, u"page": 15, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"ほら、あっちのイルミネーション綺麗だよ。行ってみよう？", u"text_ko": u"봐, 저쪽 일루미네이션 예쁘다. 가 볼까?", u"start_sec": 1097.8, u"end_sec": 1104.75}, {u"index": 163, u"page": 15, u"speaker_jp": u"真央", u"speaker_ko": u"마오", u"text_jp": u"うむ！", u"text_ko": u"음!", u"start_sec": 1104.8, u"end_sec": 1106.1}, {u"index": 164, u"page": 15, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"はい！", u"text_ko": u"네!", u"start_sec": 1106.1, u"end_sec": 1107.7}, {u"index": 165, u"page": 15, u"speaker_jp": u"海晴", u"speaker_ko": u"미하루", u"text_jp": u"そうだね。", u"text_ko": u"그러자.", u"start_sec": 1108.85, u"end_sec": 1111.2}, {u"index": 166, u"page": 15, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『結局、閉園時間を少し過ぎるまでいてしまいました。わたしたち以外にもいましたけれど、スタッフさんにはちゃんと謝りました』", u"text_ko": u"『결국 폐장 시간을 조금 넘길 때까지 머물고 말았습니다. 저희 말고도 남은 사람들이 있었지만, 직원분께는 제대로 사과드렸습니다』", u"start_sec": 1112.9, u"end_sec": 1124.9}, {u"index": 167, u"page": 15, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『でも、楽しい日はまだ終わりません！』", u"text_ko": u"『하지만 즐거운 날은 아직 끝나지 않았습니다!』", u"start_sec": 1124.9, u"end_sec": 1130.85}, {u"index": 168, u"page": 15, u"speaker_jp": u"直未", u"speaker_ko": u"나오미", u"text_jp": u"『これから帰りの電車も、明日の学校も明後日も、ずっと――』", u"text_ko": u"『이제부터 돌아가는 전철도, 내일 학교도, 모레도, 앞으로도 계속――』", u"start_sec": 1130.85, u"end_sec": 1145.45}]}, {u"id": 3, u"wav_filename": u"03_Present.wav", u"duration_sec": 613.3, u"title_jp": u"プレゼント", u"title_en": u"Present", u"title_ko": u"선물", u"summary_jp": u"これは、秘められた物語。本編クリア後にお楽しみください。", u"summary_ko": u"이것은 감춰진 이야기. 본편을 클리어한 뒤에 감상해 주십시오.", u"spoiler": True, u"lines": [{u"index": 1, u"page": 16, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"『ドラマCDをお楽しみ中の皆さんにお知らせです』", u"text_ko": u"『드라마 CD를 감상하고 계신 여러분께 안내 말씀드립니다』", u"start_sec": 0.45, u"end_sec": 4.55}, {u"index": 2, u"page": 16, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"『このトラックは、FATALTWELVE本編に関する重要なネタバレを含んでいるため、本編のエンディングコンプリート後にお聞きいただくことをおすすめします』", u"text_ko": u"『이번 트랙은 FATAL TWELVE 본편에 관한 중요한 스포일러를 포함하고 있으므로, 본편의 모든 엔딩을 클리어하신 뒤에 감상하시기를 권장합니다』", u"start_sec": 4.55, u"end_sec": 17.05}, {u"index": 3, u"page": 16, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"『……ほんと、だからね。後悔しても知らないから、ちゃんと考えてから聞くこと』", u"text_ko": u"『……진짜라니까. 나중에 후회해도 난 모르니까 잘 생각하고 들어야 해』", u"start_sec": 17.05, u"end_sec": 29.15}, {u"index": 4, u"page": 16, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"『それでは、お楽しみください』", u"text_ko": u"『그럼, 즐겁게 감상해 주세요』", u"start_sec": 29.15, u"end_sec": 36.3}, {u"index": 5, u"page": 17, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"『KICKSTARTER特典ドラマCD、プレゼント』", u"text_ko": u"『KICKSTARTER 특전 드라마 CD, 선물』", u"start_sec": 36.3, u"end_sec": 44.0}, {u"index": 6, u"page": 17, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"まさかパルカの正体が人間で、しかも私のひいおばあちゃんの妹だったなんて……。", u"text_ko": u"설마 파르카의 정체가 인간이었고, 게다가 내 고조할머니의 여동생이었을 줄이야…….", u"start_sec": 44.0, u"end_sec": 58.85}, {u"index": 7, u"page": 17, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"……確か前に、妙に人間臭い様子のパルカが出てくる夢を見たっけ。あれ、実は本当だったりして。", u"text_ko": u"……그러고 보니 예전에, 묘하게 인간미 넘치는 파르카가 나오는 꿈을 꿨었지. 그거 사실은 진짜였을지도 모르겠네.", u"start_sec": 58.85, u"end_sec": 73.0}, {u"index": 8, u"page": 17, u"speaker_jp": u"レテ", u"speaker_ko": u"레테", u"text_jp": u"にゃお？", u"text_ko": u"냐옹?", u"start_sec": 73.0, u"end_sec": 75.9}, {u"index": 9, u"page": 17, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"ふふ、分かってる。", u"text_ko": u"후후, 알고 있어.", u"start_sec": 75.9, u"end_sec": 79.95}, {u"index": 10, u"page": 17, u"speaker_jp": u"レテ", u"speaker_ko": u"레테", u"text_jp": u"にゃーお。", u"text_ko": u"냐아옹.", u"start_sec": 79.95, u"end_sec": 81.9}, {u"index": 11, u"page": 17, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"そういえば私たちの持ってるカードブック、ダイアナさんがリンダさんに送った日記帳を模してるんだったね。", u"text_ko": u"그러고 보니 우리가 가진 카드북은 다이아나 씨가 린다 씨에게 선물한 일기장을 본뜬 거였지.", u"start_sec": 81.9, u"end_sec": 94.05}, {u"index": 12, u"page": 17, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"あんたは、ダイアナさんが一生懸命日記帳を手作りしてるところ、見てたのかな。", u"text_ko": u"너는 다이아나 씨가 열심히 손수 일기장을 만드는 모습을 지켜보고 있었으려나.", u"start_sec": 94.05, u"end_sec": 100.85}, {u"index": 13, u"page": 17, u"speaker_jp": u"レテ", u"speaker_ko": u"레테", u"text_jp": u"にゃー。", u"text_ko": u"냐아.", u"start_sec": 100.85, u"end_sec": 106.3}, {u"index": 14, u"page": 17, u"speaker_jp": u"凛火", u"speaker_ko": u"린카", u"text_jp": u"ま、教えようがないよね。うん……じゃ、おやすみ。", u"text_ko": u"뭐, 알려 줄 방법이 없겠지. 응…… 그럼 잘 자.", u"start_sec": 106.3, u"end_sec": 122.4}, {u"index": 15, u"page": 17, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"こそこそ、こそこそ。", u"text_ko": u"살금살금, 살금살금.", u"start_sec": 122.4, u"end_sec": 129.8}, {u"index": 16, u"page": 17, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"リンダはもう寝た……ようですわね。さーて、今日も頑張りますわよ！", u"text_ko": u"린다는 벌써 잠든…… 모양이군요. 자아, 오늘도 힘내 보겠어요!", u"start_sec": 129.8, u"end_sec": 138.55}, {u"index": 17, u"page": 17, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"ワタクシの手作りの日記帳。もうすぐ完成ですわ。", u"text_ko": u"제가 직접 만든 일기장. 이제 곧 완성이랍니다.", u"start_sec": 138.55, u"end_sec": 143.95}, {u"index": 18, u"page": 17, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"お父様はワタクシたちが成人したら、時計を送ってくださるとおっしゃってくれましたけれど、リンダはすぐにでも時計が欲しそうでしたもの。", u"text_ko": u"아버님께서는 저희가 성인이 되면 시계를 선물해 주시겠다고 말씀하셨지만, 린다는 당장이라도 시계를 갖고 싶어 했으니까요.", u"start_sec": 143.95, u"end_sec": 155.0}, {u"index": 19, u"page": 17, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"時を刻むもの……時計はあげられませんけれど、時を記録するものはワタクシがプレゼントできますわ。", u"text_ko": u"시간을 새기는 물건…… 시계는 줄 수 없지만, 시간을 기록하는 물건이라면 제가 선물해 줄 수 있답니다.", u"start_sec": 155.0, u"end_sec": 166.8}, {u"index": 20, u"page": 18, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"お父様の工房から、歯車や金具を頂戴いたしましたので、装丁はこれでばっちり、でございますし。", u"text_ko": u"아버님의 공방에서 톱니바퀴와 금속 장식을 얻어 왔으니, 표지 장정은 이걸로 완벽하답니다.", u"start_sec": 166.8, u"end_sec": 175.25}, {u"index": 21, u"page": 18, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"リンダのお誕生日会はもう明日。もう今晩しかありませんし、頑張りますわ。", u"text_ko": u"린다의 생일 파티는 바로 내일. 이제 오늘 밤밖에 남지 않았으니 열심히 해야겠어요.", u"start_sec": 175.25, u"end_sec": 180.7}, {u"index": 22, u"page": 18, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"んっしょ、んっしょ……。", u"text_ko": u"영차, 영차…….", u"start_sec": 180.7, u"end_sec": 187.3}, {u"index": 23, u"page": 18, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"しかし、思ったよりも随分時間がかかってしまいましたわ。", u"text_ko": u"하지만 생각했던 것보다 시간이 꽤 오래 걸려 버렸군요.", u"start_sec": 187.3, u"end_sec": 194.15}, {u"index": 24, u"page": 18, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"お父様にもう少し、工作のことを教わっていればよかったかもしれません。", u"text_ko": u"아버님께 공작하는 법을 조금 더 배워 두었으면 좋았을지도 모르겠어요.", u"start_sec": 194.15, u"end_sec": 204.65}, {u"index": 25, u"page": 18, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"あら、弱音を吐いてはいけませんわね。", u"text_ko": u"어머, 약한 소리를 해서는 안 되겠지요.", u"start_sec": 204.65, u"end_sec": 208.35}, {u"index": 26, u"page": 18, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"少し不格好なところもあるはありますけれど……、間もなく完成ですもの。", u"text_ko": u"조금 엉성한 구석이 있기는 하지만…… 이제 곧 완성이니까요.", u"start_sec": 208.35, u"end_sec": 214.5}, {u"index": 27, u"page": 18, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"えっと、ここにはこの金色の金具をつけて……、後ろからねじで止めまして……。", u"text_ko": u"어디 보자, 여기에는 이 금색 장식을 달고…… 뒤쪽에서 나사로 고정한 다음…….", u"start_sec": 214.5, u"end_sec": 223.3}, {u"index": 28, u"page": 18, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"うふふ。リンダの喜ぶ顔が目に浮かびますわ。", u"text_ko": u"우후후. 린다가 기뻐할 얼굴이 눈에 선하답니다.", u"start_sec": 223.3, u"end_sec": 228.25}, {u"index": 29, u"page": 18, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"そして、驚く顔も。", u"text_ko": u"그리고 깜짝 놀랄 얼굴도요.", u"start_sec": 228.25, u"end_sec": 232.3}, {u"index": 30, u"page": 18, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"もう、猫の手も借りたいところですわ。", u"text_ko": u"정말이지, 고양이 손이라도 빌리고 싶은 심정이랍니다.", u"start_sec": 232.3, u"end_sec": 237.35}, {u"index": 31, u"page": 18, u"speaker_jp": u"レオ", u"speaker_ko": u"레오", u"text_jp": u"にゃーお。", u"text_ko": u"냐아옹.", u"start_sec": 237.35, u"end_sec": 241.0}, {u"index": 32, u"page": 18, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"あら、レオではありませんの。いつの間にいらっしゃったのですか？", u"text_ko": u"어머나, 레오 아니신가요. 어느 틈에 오셨나요?", u"start_sec": 241.0, u"end_sec": 247.0}, {u"index": 33, u"page": 18, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"どうぞ、お隣りへ。でも静かにしていてくださいね。貴方が鳴くと、リンダが目を覚ましてしまうかもしれませんもの。", u"text_ko": u"자, 제 옆자리로 오세요. 하지만 조용히 해 주셔야 해요. 당신이 울면 린다가 잠에서 깨어 버릴지도 모르니까요.", u"start_sec": 247.0, u"end_sec": 256.05}, {u"index": 34, u"page": 18, u"speaker_jp": u"レオ", u"speaker_ko": u"레오", u"text_jp": u"にゃー。", u"text_ko": u"냐아.", u"start_sec": 256.05, u"end_sec": 258.25}, {u"index": 35, u"page": 18, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"あら、ワタクシのお手伝いをしに来てくださったのかしら？", u"text_ko": u"어머, 저를 도와주러 오신 건가요?", u"start_sec": 258.25, u"end_sec": 264.75}, {u"index": 36, u"page": 18, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"お気遣いは嬉しいですけれど、お気持ちだけで結構ですわ。", u"text_ko": u"배려해 주시는 건 기쁘지만, 마음만 감사히 받겠어요.", u"start_sec": 264.75, u"end_sec": 270.0}, {u"index": 37, u"page": 18, u"speaker_jp": u"レオ", u"speaker_ko": u"레오", u"text_jp": u"にゃ？", u"text_ko": u"냐?", u"start_sec": 270.0, u"end_sec": 271.45}, {u"index": 38, u"page": 19, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"これは、ワタクシが一人で完成させるのですわ。ふふん、えっへん、なのですわ。", u"text_ko": u"이건 제가 혼자 힘으로 완성할 거랍니다. 후훗, 에헴, 이랍니다.", u"start_sec": 271.45, u"end_sec": 280.8}, {u"index": 39, u"page": 19, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"夜更かしが続いているのでお昼寝の時間も長くなってしまっていますけれど。", u"text_ko": u"계속 밤을 새우다 보니 낮잠 자는 시간도 길어지고 말았지만요.", u"start_sec": 280.8, u"end_sec": 285.95}, {u"index": 40, u"page": 19, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"リンダを驚かせるためには仕方がありませんわ。", u"text_ko": u"린다를 깜짝 놀라게 해 주려면 어쩔 수 없답니다.", u"start_sec": 285.95, u"end_sec": 291.1}, {u"index": 41, u"page": 19, u"speaker_jp": u"レオ", u"speaker_ko": u"레오", u"text_jp": u"にゃあ……。", u"text_ko": u"냐아…….", u"start_sec": 291.1, u"end_sec": 295.55}, {u"index": 42, u"page": 19, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"それではレオ、貴方はワタクシの応援をしてくださいませ。", u"text_ko": u"그러니 레오, 당신은 저를 응원해 주셔요.", u"start_sec": 295.55, u"end_sec": 300.5}, {u"index": 43, u"page": 19, u"speaker_jp": u"レオ", u"speaker_ko": u"레오", u"text_jp": u"にゃ。", u"text_ko": u"냐.", u"start_sec": 300.5, u"end_sec": 303.7}, {u"index": 44, u"page": 19, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"はい、にゃっ、にゃっ、にゃっ、にゃっ。", u"text_ko": u"자, 냐앗, 냐앗, 냐앗, 냐앗.", u"start_sec": 303.7, u"end_sec": 307.55}, {u"index": 45, u"page": 19, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"うふふ、レオが応援してくださると、ワタクシの手も早くなりますわ。頑張りましょうね、レオ。", u"text_ko": u"우후후, 레오가 응원해 주시니 제 손놀림도 빨라지는군요. 함께 힘내요, 레오.", u"start_sec": 307.55, u"end_sec": 315.65}, {u"index": 46, u"page": 19, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"あと……少し……ですわね。", u"text_ko": u"이제…… 조금만 더…… 하면 되는군요.", u"start_sec": 315.65, u"end_sec": 323.35}, {u"index": 47, u"page": 19, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"けれどワタクシ、少しおねむでございますわ。", u"text_ko": u"하지만 저, 조금 졸음이 몰려온답니다.", u"start_sec": 323.35, u"end_sec": 327.7}, {u"index": 48, u"page": 19, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"いえ、駄目ですわね。もう少しなのですから、頑張りませんと！", u"text_ko": u"아뇨, 이러면 안 되지요. 조금만 더 하면 끝나니까 힘을 내야죠!", u"start_sec": 327.7, u"end_sec": 340.15}, {u"index": 49, u"page": 19, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"頑張りませんと……むにゃ……。", u"text_ko": u"힘을 내야 하는데…… 음냐…….", u"start_sec": 340.15, u"end_sec": 345.8}, {u"index": 50, u"page": 19, u"speaker_jp": u"レオ", u"speaker_ko": u"레오", u"text_jp": u"にゃ！", u"text_ko": u"냐!", u"start_sec": 345.8, u"end_sec": 347.4}, {u"index": 51, u"page": 19, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"はっ！　今、ワタクシ寝ていました？", u"text_ko": u"핫! 방금 저 졸았나요?", u"start_sec": 347.45, u"end_sec": 350.6}, {u"index": 52, u"page": 19, u"speaker_jp": u"レオ", u"speaker_ko": u"레오", u"text_jp": u"にゃ", u"text_ko": u"냐", u"start_sec": 352.5, u"end_sec": 354.25}, {u"index": 53, u"page": 19, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"これで目が覚めたので大丈夫……むにゃ……。", u"text_ko": u"이제 잠이 확 깼으니 괜찮…… 음냐…….", u"start_sec": 356.2, u"end_sec": 363.4}, {u"index": 54, u"page": 19, u"speaker_jp": u"レオ", u"speaker_ko": u"레오", u"text_jp": u"にゃーお……。", u"text_ko": u"냐아옹…….", u"start_sec": 363.8, u"end_sec": 365.3}, {u"index": 55, u"page": 19, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"すー、すー。", u"text_ko": u"새근, 새근.", u"start_sec": 365.45, u"end_sec": 368.35}, {u"index": 56, u"page": 19, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"むにゃ……。", u"text_ko": u"음냐…….", u"start_sec": 368.35, u"end_sec": 379.2}, {u"index": 57, u"page": 20, u"speaker_jp": u"リンダ", u"speaker_ko": u"린다", u"text_jp": u"あら。ダイアナったら、またこんなところで寝てるのね。", u"text_ko": u"어머. 다이아나도 참, 또 이런 데서 자고 있네.", u"start_sec": 379.2, u"end_sec": 392.4}, {u"index": 58, u"page": 20, u"speaker_jp": u"リンダ", u"speaker_ko": u"린다", u"text_jp": u"レオまで一緒に。もう、レオはダイアナを甘やかすんだから。", u"text_ko": u"레오까지 같이 말이지. 참, 레오는 다이아나를 너무 오냐오냐한다니까.", u"start_sec": 392.4, u"end_sec": 400.6}, {u"index": 59, u"page": 20, u"speaker_jp": u"リンダ", u"speaker_ko": u"린다", u"text_jp": u"夜更かしして一体何を……あら……。", u"text_ko": u"밤늦게까지 대체 뭘 하느라…… 어머…….", u"start_sec": 400.6, u"end_sec": 408.0}, {u"index": 60, u"page": 20, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"すーっ、すー……。", u"text_ko": u"새근, 새근…….", u"start_sec": 408.0, u"end_sec": 415.65}, {u"index": 61, u"page": 20, u"speaker_jp": u"レオ", u"speaker_ko": u"레오", u"text_jp": u"ぐるる……。", u"text_ko": u"그르릉…….", u"start_sec": 415.65, u"end_sec": 422.7}, {u"index": 62, u"page": 20, u"speaker_jp": u"リンダ", u"speaker_ko": u"린다", u"text_jp": u"もう、仕方がないわね。見なかったことにしてあげる。", u"text_ko": u"참, 못 말린다니까. 못 본 걸로 해 줄게.", u"start_sec": 422.7, u"end_sec": 431.35}, {u"index": 63, u"page": 20, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"リンダ……レオ……お父様……お母様……みんなずっと……一緒に……ですわ……。", u"text_ko": u"린다…… 레오…… 아버님…… 어머님…… 모두 영원히…… 함께……랍니다…….", u"start_sec": 431.35, u"end_sec": 455.8}, {u"index": 64, u"page": 20, u"speaker_jp": u"リンダ", u"speaker_ko": u"린다", u"text_jp": u"はあ。もうこれじゃ、注意する気も失せちゃうわね。", u"text_ko": u"하아. 이래서야 혼낼 마음도 싹 사라져 버리네.", u"start_sec": 455.8, u"end_sec": 467.2}, {u"index": 65, u"page": 20, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"リンダは……むにゃ……怒ると怖いですわ……", u"text_ko": u"린다는…… 음냐…… 화내면 무섭답니다……", u"start_sec": 467.2, u"end_sec": 478.35}, {u"index": 66, u"page": 20, u"speaker_jp": u"リンダ", u"speaker_ko": u"린다", u"text_jp": u"前言撤回。もー、何の夢を見てるんだか。", u"text_ko": u"방금 한 말 취소. 참 나, 대체 무슨 꿈을 꾸고 있는 건지.", u"start_sec": 478.35, u"end_sec": 485.55}, {u"index": 67, u"page": 20, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"はっ、ワタクシ、寝てました？", u"text_ko": u"핫, 저 잠들었었나요?", u"start_sec": 485.55, u"end_sec": 489.95}, {u"index": 68, u"page": 20, u"speaker_jp": u"レオ", u"speaker_ko": u"레오", u"text_jp": u"にゃにゃっ！", u"text_ko": u"냐냐앗!", u"start_sec": 489.95, u"end_sec": 494.25}, {u"index": 69, u"page": 20, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"あら、綺麗な朝日ですこと。って、いつの間にか朝ですわ！", u"text_ko": u"어머, 참 아름다운 아침 해군요. 가 아니라, 어느새 아침이잖아요!", u"start_sec": 494.25, u"end_sec": 497.9}, {u"index": 70, u"page": 20, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"日記も材料も出しっぱなしでしたけれど……そろー、リンダはまだ寝ていらっしゃいますでしょうか。", u"text_ko": u"일기장도 재료도 다 늘어놓은 채였는데…… 살금, 린다는 아직 자고 있으려나요.", u"start_sec": 497.9, u"end_sec": 508.3}, {u"index": 71, u"page": 20, u"speaker_jp": u"リンダ", u"speaker_ko": u"린다", u"text_jp": u"くー。", u"text_ko": u"쿨~.", u"start_sec": 508.3, u"end_sec": 510.5}, {u"index": 72, u"page": 20, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"今日はリンダがお寝坊さんで助かりましたわ。", u"text_ko": u"오늘은 린다가 늦잠을 자 준 덕분에 살았군요.", u"start_sec": 510.5, u"end_sec": 514.75}, {u"index": 73, u"page": 20, u"speaker_jp": u"ダイアナ", u"speaker_ko": u"다이아나", u"text_jp": u"今のうちに、完成させてしまいましょう、レオ。", u"text_ko": u"지금 이 틈에 얼른 완성해 버리도록 해요, 레오.", u"start_sec": 514.75, u"end_sec": 527.75}, {u"index": 74, u"page": 20, u"speaker_jp": u"レオ", u"speaker_ko": u"레오", u"text_jp": u"にゃー！", u"text_ko": u"냐아!", u"start_sec": 527.75, u"end_sec": 537.1}, {u"index": 75, u"page": 21, u"speaker_jp": u"レテ", u"speaker_ko": u"레테", u"text_jp": u"彼女に言われてつい……思い出してしまったようだ。", u"text_ko": u"그녀의 말을 듣고 그만…… 옛일이 떠오르고 만 모양이다.", u"start_sec": 537.1, u"end_sec": 543.45}, {u"index": 76, u"page": 21, u"speaker_jp": u"レテ", u"speaker_ko": u"레테", u"text_jp": u"今となっては、過去はもはや泡沫の夢のはずなのだけれど。", u"text_ko": u"이제 와서는, 과거란 그저 물거품 같은 꿈에 불과할 터인데도.", u"start_sec": 543.45, u"end_sec": 550.6}, {u"index": 77, u"page": 21, u"speaker_jp": u"レテ", u"speaker_ko": u"레테", u"text_jp": u"その頃、言葉を理解していなくとも、私たちは心で通じ合うことができていたかな。", u"text_ko": u"그 시절, 말을 이해하지는 못했어도 우리는 마음으로 서로 통하고 있었으려나.", u"start_sec": 550.6, u"end_sec": 560.5}, {u"index": 78, u"page": 21, u"speaker_jp": u"レテ", u"speaker_ko": u"레테", u"text_jp": u"言葉を手に入れてからの方がお互いの気持ちが分からないとは、皮肉なものだね。", u"text_ko": u"말을 얻고 나서야 도리어 서로의 마음을 알 수 없게 되었다니, 참 얄궂은 일이지.", u"start_sec": 560.5, u"end_sec": 572.1}, {u"index": 79, u"page": 21, u"speaker_jp": u"レテ", u"speaker_ko": u"레테", u"text_jp": u"もっとも、それこそが運命だ。", u"text_ko": u"하긴, 그것이야말로 운명이다.", u"start_sec": 572.1, u"end_sec": 575.9}, {u"index": 80, u"page": 21, u"speaker_jp": u"レテ", u"speaker_ko": u"레테", u"text_jp": u"さて、私の狂言回しも間もなく終わる。", u"text_ko": u"자, 나의 해설자 역할도 이제 곧 끝난다.", u"start_sec": 575.9, u"end_sec": 585.15}, {u"index": 81, u"page": 21, u"speaker_jp": u"レテ", u"speaker_ko": u"레테", u"text_jp": u"今しばらく、過ぎ去りし夢に溺れるとしよう。", u"text_ko": u"지금은 잠시 더, 흘러간 옛 꿈에 잠겨 보기로 하자.", u"start_sec": 585.15, u"end_sec": 598.6}]}]}

    # 전용 오디오 채널 등록 (Ren'Py 6.99.14.3 / 7.3.5 호환)
    renpy.music.register_channel(
        F12_VD_CHANNEL,
        mixer="voice",
        loop=False,
        stop_on_mute=False,
        tight=False,
    )

    class _F12VDState(object):
        scanned = False
        wav_dir = None
        track_files = {}       # track_id (int) -> abs path (unicode)
        track_durations = {}   # track_id (int) -> float seconds
        virtual_map = {}       # "__f12_vd__/track_1.wav" -> abs path (unicode)
        playing_track = None   # int or None
        paused = False
        last_pos = 0.0
        play_started_at = 0.0
        active_line_idx = -1
        last_scrolled_idx = -1
        bgm_suspended = False
        bgm_was_paused = False
        spoiler_ack = False
        show_jp = False
        auto_follow = True

    _f12_vd_prev_open = config.file_open_callback
    _f12_vd_prev_loadable = config.loadable_callback

    def _f12_vd_file_open(name):
        if isinstance(name, basestring) and name.startswith(F12_VD_VPREFIX):
            p = _F12VDState.virtual_map.get(name)
            if p and _f12_vd_os.path.isfile(p):
                return open(p, "rb")
        if _f12_vd_prev_open is not None:
            return _f12_vd_prev_open(name)
        return None

    def _f12_vd_loadable(name):
        if isinstance(name, basestring) and name.startswith(F12_VD_VPREFIX):
            p = _F12VDState.virtual_map.get(name)
            if p and _f12_vd_os.path.isfile(p):
                return True
        if _f12_vd_prev_loadable is not None:
            return _f12_vd_prev_loadable(name)
        return False

    config.file_open_callback = _f12_vd_file_open
    config.loadable_callback = _f12_vd_loadable

    def _f12_vd_u(path_val):
        if isinstance(path_val, unicode):
            return path_val
        try:
            return path_val.decode("utf-8")
        except Exception:
            try:
                return path_val.decode("mbcs")
            except Exception:
                return unicode(path_val, errors="replace")

    def f12_vd_esc(text):
        if not text:
            return u""
        s = _f12_vd_u(text)
        return s.replace(u"{", u"{{").replace(u"[", u"[[")

    def f12_vd_fmt_time(sec):
        if sec is None or sec < 0:
            sec = 0.0
        total = int(sec)
        m = total // 60
        s = total % 60
        return u"%02d:%02d" % (m, s)

    def f12_vd_tab_label():
        lang = getattr(_preferences, "language", None)
        if lang == "korean":
            return u"드라마 CD"
        if lang == "english":
            return u"Drama CD"
        return u"ドラマCD"

    def f12_vd_get_track(track_id):
        for tr in F12_VD_DATA.get("tracks", []):
            if tr["id"] == track_id:
                return tr
        return None

    def f12_vd_track3_unlocked():
        if getattr(renpy.game.persistent, "TRUE_clear", False):
            return True
        try:
            if f12_bonus_enabled():
                return True
        except Exception:
            pass
        return bool(_F12VDState.spoiler_ack)

    def _f12_vd_read_wav_duration(abs_path, fallback):
        try:
            fp = open(abs_path, "rb")
            try:
                hdr = fp.read(12)
                if len(hdr) == 12 and hdr[:4] == "RIFF" and hdr[8:12] == "WAVE":
                    byte_rate = 0
                    data_size = 0
                    while True:
                        ch = fp.read(8)
                        if len(ch) < 8:
                            break
                        cid, csz = _f12_vd_struct.unpack("<4sI", ch)
                        if cid == "fmt ":
                            fmt_data = fp.read(csz)
                            if len(fmt_data) >= 12:
                                byte_rate = _f12_vd_struct.unpack("<I", fmt_data[8:12])[0]
                        elif cid == "data":
                            data_size = csz
                            break
                        else:
                            fp.seek(csz + (csz & 1), 1)
                    if byte_rate > 0 and data_size > 0:
                        return float(data_size) / float(byte_rate)
            finally:
                fp.close()
        except Exception:
            pass
        return float(fallback or 0.0)

    def _f12_vd_candidate_dirs():
        env_dir = _f12_vd_os.environ.get("F12_DRAMA_WAV_DIR", "")
        if env_dir:
            env_u = _f12_vd_u(env_dir).strip()
            if env_u == u"__NONE__":
                return []
            cands = [env_u]
        else:
            cands = []

        base = _f12_vd_u(config.basedir)
        rel_list = [
            (u"DLC", u"Fatal Twelve Mini Voice Drama", u"WAV"),
            (u"DLC", u"Fatal Twelve - Mini Voice Drama", u"WAV"),
            (u"Fatal Twelve Mini Voice Drama", u"WAV"),
            (u"DLC", u"Fatal Twelve Mini Voice Drama"),
            (u"DLC", u"WAV"),
            (u"DLC",),
            (u"WAV",),
            (u"game", u"DLC", u"Fatal Twelve Mini Voice Drama", u"WAV"),
            (u"game", u"DLC", u"WAV"),
        ]
        for parts in rel_list:
            cands.append(_f12_vd_os.path.join(base, *parts))
        return cands

    def _f12_vd_match_in_dir(directory):
        if not directory or not _f12_vd_os.path.isdir(directory):
            return {}
        try:
            entries = _f12_vd_os.listdir(directory)
        except Exception:
            return {}

        wavs = []
        for fn in entries:
            fnu = _f12_vd_u(fn)
            if fnu.lower().endswith(u".wav"):
                full = _f12_vd_os.path.join(directory, fnu)
                if _f12_vd_os.path.isfile(full):
                    wavs.append((fnu, fnu.lower(), full))
        if not wavs:
            return {}
        wavs.sort(key=lambda x: x[1])

        matched = {}
        for tr in F12_VD_DATA.get("tracks", []):
            tid = tr["id"]
            expected = tr.get("wav_filename", u"").lower()
            prefix = u"%02d" % tid
            found = None
            for fnu, low, full in wavs:
                if expected and low == expected:
                    found = full
                    break
            if found is None:
                for fnu, low, full in wavs:
                    if low.startswith(prefix):
                        found = full
                        break
            if found is not None:
                matched[tid] = found
        return matched

    def f12_vd_scan_audio(force=False):
        if _F12VDState.scanned and not force:
            return _F12VDState.track_files

        best_dir = None
        best_map = {}
        merged_map = {}

        for d in _f12_vd_candidate_dirs():
            found = _f12_vd_match_in_dir(d)
            if len(found) > len(best_map):
                best_map = found
                best_dir = d
            for tid, path in found.items():
                if tid not in merged_map:
                    merged_map[tid] = path
            if len(best_map) == len(F12_VD_DATA.get("tracks", [])):
                break

        final_map = best_map if len(best_map) >= len(merged_map) else merged_map
        _F12VDState.scanned = True
        _F12VDState.wav_dir = best_dir if final_map else None
        _F12VDState.track_files = final_map
        _F12VDState.virtual_map = {}
        _F12VDState.track_durations = {}

        for tr in F12_VD_DATA.get("tracks", []):
            tid = tr["id"]
            if tid in final_map:
                vname = F12_VD_VPREFIX + ("track_%02d.wav" % tid)
                _F12VDState.virtual_map[vname] = final_map[tid]
                _F12VDState.track_durations[tid] = _f12_vd_read_wav_duration(
                    final_map[tid], tr.get("duration_sec", 0.0)
                )
            else:
                _F12VDState.track_durations[tid] = float(tr.get("duration_sec", 0.0))

        try:
            renpy.loader.loadable_cache.clear()
        except Exception:
            pass

        return final_map

    def f12_vd_has_audio(track_id=None):
        f12_vd_scan_audio(False)
        if track_id is None:
            return bool(_F12VDState.track_files)
        return track_id in _F12VDState.track_files

    def f12_vd_duration(track_id):
        f12_vd_scan_audio(False)
        tr = f12_vd_get_track(track_id)
        fallback = float(tr.get("duration_sec", 0.0)) if tr else 0.0
        return _F12VDState.track_durations.get(track_id, fallback)

    def _f12_vd_suspend_bgm():
        if not _F12VDState.bgm_suspended:
            try:
                _F12VDState.bgm_was_paused = bool(renpy.music.get_pause("music"))
                renpy.music.set_pause(True, channel="music")
                _F12VDState.bgm_suspended = True
            except Exception:
                pass

    def _f12_vd_restore_bgm():
        if _F12VDState.bgm_suspended:
            try:
                renpy.music.set_pause(_F12VDState.bgm_was_paused, channel="music")
            except Exception:
                pass
            _F12VDState.bgm_suspended = False

    def f12_vd_find_line_idx(track, pos):
        if not track:
            return -1
        lines = track.get("lines") or []
        if not lines:
            return -1
        best = 0
        for idx, ln in enumerate(lines):
            if pos >= ln.get("start_sec", 0.0):
                best = idx
            else:
                break
        return best

    def f12_vd_current_pos(track_id):
        if _F12VDState.playing_track != track_id:
            return 0.0
        if not _F12VDState.paused:
            try:
                p = renpy.music.get_pos(F12_VD_CHANNEL)
                if p is not None and p >= 0.0:
                    _F12VDState.last_pos = float(p)
            except Exception:
                pass
        dur = f12_vd_duration(track_id)
        if dur > 0.0:
            return max(0.0, min(dur, _F12VDState.last_pos))
        return max(0.0, _F12VDState.last_pos)

    def f12_vd_play(track_id, start_sec=0.0, keep_scroll=False):
        f12_vd_scan_audio(False)
        if track_id not in _F12VDState.track_files:
            return
        dur = f12_vd_duration(track_id)
        pos = max(0.0, float(start_sec))
        if dur > 1.0 and pos >= dur - 0.2:
            pos = max(0.0, dur - 0.5)

        vname = F12_VD_VPREFIX + ("track_%02d.wav" % track_id)
        spec = ("<from %.2f>%s" % (pos, vname)) if pos > 0.05 else vname

        _f12_vd_suspend_bgm()
        renpy.music.set_pause(False, channel=F12_VD_CHANNEL)
        renpy.music.play(spec, channel=F12_VD_CHANNEL, loop=False, fadeout=0.0, fadein=0.0)

        _F12VDState.playing_track = track_id
        _F12VDState.paused = False
        _F12VDState.last_pos = pos
        _F12VDState.play_started_at = _f12_vd_time.time()
        tr = f12_vd_get_track(track_id)
        idx = f12_vd_find_line_idx(tr, pos)
        _F12VDState.active_line_idx = idx
        _F12VDState.last_scrolled_idx = idx if keep_scroll else -1
        renpy.restart_interaction()

    def f12_vd_toggle_play(track_id):
        if not f12_vd_has_audio(track_id):
            return
        if _F12VDState.playing_track == track_id:
            if _F12VDState.paused:
                _f12_vd_suspend_bgm()
                renpy.music.set_pause(False, channel=F12_VD_CHANNEL)
                _F12VDState.paused = False
                _F12VDState.play_started_at = _f12_vd_time.time()
            else:
                _F12VDState.last_pos = f12_vd_current_pos(track_id)
                renpy.music.set_pause(True, channel=F12_VD_CHANNEL)
                _F12VDState.paused = True
            renpy.restart_interaction()
        else:
            f12_vd_play(track_id, 0.0)

    def f12_vd_seek_rel(track_id, delta):
        if not f12_vd_has_audio(track_id):
            return
        cur = f12_vd_current_pos(track_id) if _F12VDState.playing_track == track_id else 0.0
        target = max(0.0, cur + float(delta))
        f12_vd_play(track_id, target)

    def f12_vd_stop(restore_bgm=True):
        try:
            renpy.music.stop(channel=F12_VD_CHANNEL, fadeout=0.0)
            renpy.music.set_pause(False, channel=F12_VD_CHANNEL)
        except Exception:
            pass
        _F12VDState.playing_track = None
        _F12VDState.paused = False
        _F12VDState.last_pos = 0.0
        _F12VDState.active_line_idx = -1
        _F12VDState.last_scrolled_idx = -1
        if restore_bgm:
            _f12_vd_restore_bgm()
        renpy.restart_interaction()

    def f12_vd_on_leave():
        try:
            renpy.music.stop(channel=F12_VD_CHANNEL, fadeout=0.0)
            renpy.music.set_pause(False, channel=F12_VD_CHANNEL)
        except Exception:
            pass
        _F12VDState.playing_track = None
        _F12VDState.paused = False
        _F12VDState.last_pos = 0.0
        _F12VDState.active_line_idx = -1
        _F12VDState.last_scrolled_idx = -1
        _f12_vd_restore_bgm()

    def f12_vd_rescan():
        was_playing = _F12VDState.playing_track
        f12_vd_scan_audio(force=True)
        if was_playing is not None and was_playing not in _F12VDState.track_files:
            f12_vd_stop(restore_bgm=True)
        else:
            renpy.restart_interaction()

    def f12_vd_scroll_to_line(adj, track, line_idx, show_jp):
        if adj is None or not track or line_idx is None or line_idx < 0:
            return
        lines = track.get("lines") or []
        if not lines:
            return
        est = []
        total = 0.0
        for ln in lines:
            ko_len = len(ln.get("text_ko", u""))
            h = 30.0 + (max(0, ko_len - 1) // 46) * 20.0
            if show_jp and ln.get("text_jp"):
                jp_len = len(ln.get("text_jp", u""))
                h += 18.0 + (max(0, jp_len - 1) // 50) * 16.0
            est.append(total)
            total += h + 4.0
        if total <= 0.0:
            return
        idx = min(line_idx, len(est) - 1)
        frac = est[idx] / total
        rng = adj.range
        page = adj.page or 338.0
        if rng > 0:
            target = frac * (rng + page) - page * 0.30
            target = max(0.0, min(float(rng), target))
            adj.change(target)

    def f12_vd_tick(sel_view, adj):
        tid = _F12VDState.playing_track
        if tid is None:
            return
        if not _F12VDState.paused:
            try:
                playing = renpy.music.get_playing(F12_VD_CHANNEL)
            except Exception:
                playing = None
            if playing is None and (_f12_vd_time.time() - _F12VDState.play_started_at) > 0.7:
                f12_vd_stop(restore_bgm=True)
                return
            pos = f12_vd_current_pos(tid)
            tr = f12_vd_get_track(tid)
            new_idx = f12_vd_find_line_idx(tr, pos)
            _F12VDState.active_line_idx = new_idx
            if (
                _F12VDState.auto_follow
                and sel_view == tid
                and new_idx >= 0
                and new_idx != _F12VDState.last_scrolled_idx
            ):
                _F12VDState.last_scrolled_idx = new_idx
                f12_vd_scroll_to_line(adj, tr, new_idx, _F12VDState.show_jp)
            renpy.restart_interaction()

    def f12_vd_toggle_jp():
        _F12VDState.show_jp = not _F12VDState.show_jp
        renpy.restart_interaction()

    def f12_vd_toggle_follow():
        _F12VDState.auto_follow = not _F12VDState.auto_follow
        renpy.restart_interaction()

    def f12_vd_ack_spoiler():
        _F12VDState.spoiler_ack = True
        renpy.restart_interaction()

    def f12_vd_short_wav_dir():
        d = _F12VDState.wav_dir
        if not d:
            return u"미감지"
        base = _f12_vd_u(config.basedir)
        try:
            rel = _f12_vd_os.path.relpath(d, base)
            if not rel.startswith(u".."):
                return rel.replace(u"\\", u"/")
        except Exception:
            pass
        return d.replace(u"\\", u"/")

    def f12_vd_track_cast_hint(track_id):
        tr = f12_vd_get_track(track_id)
        if not tr:
            return u""
        if tr.get("spoiler", False) and not f12_vd_track3_unlocked():
            return u"진 엔딩 스포일러 주의"
        seen = []
        for ln in tr.get("lines", []):
            sp = ln.get("speaker_ko", u"")
            if sp and sp not in seen:
                seen.append(sp)
        if len(seen) > 4:
            return u" · ".join(seen[:4]) + u" 외"
        return u" · ".join(seen)

    class F12VDSelected(Action, DictEquality):
        def __call__(self):
            return
        def get_selected(self):
            return True

    class F12VDSeekValue(BarValue):
        def __init__(self, track_id):
            self.track_id = track_id

        def changed(self, value):
            val = float(value)
            if _F12VDState.playing_track == self.track_id and abs(val - _F12VDState.last_pos) < 0.35:
                return
            f12_vd_play(self.track_id, val, keep_scroll=False)

        def get_adjustment(self):
            dur = max(1.0, f12_vd_duration(self.track_id))
            val = f12_vd_current_pos(self.track_id)
            return ui.adjustment(range=dur, value=val, changed=self.changed)

        def periodic(self, st):
            if _F12VDState.playing_track == self.track_id and not _F12VDState.paused:
                return 0.25
            return None


screen f12_voice_drama(initial_view=1):
    tag menu

    default sel_view = initial_view
    default vd_script_adj = ui.adjustment()
    default vd_booklet_adj = ui.adjustment()

    python:
        f12_vd_scan_audio(False)
        vd_tracks = F12_VD_DATA.get("tracks", [])
        vd_booklet = F12_VD_DATA.get("booklet", {})
        vd_t3_open = f12_vd_track3_unlocked()
        vd_any_audio = f12_vd_has_audio(None)
        vd_audio_cnt = len(_F12VDState.track_files)
        vd_cur_track = f12_vd_get_track(sel_view) if sel_view in (1, 2, 3) else None
        vd_track_has_audio = f12_vd_has_audio(sel_view) if vd_cur_track else False
        vd_is_playing_this = (vd_cur_track is not None and _F12VDState.playing_track == sel_view)
        vd_is_running = (vd_is_playing_this and not _F12VDState.paused)
        vd_pos = f12_vd_current_pos(sel_view) if vd_cur_track else 0.0
        vd_dur = f12_vd_duration(sel_view) if vd_cur_track else 0.0
        vd_active_idx = _F12VDState.active_line_idx if vd_is_playing_this else -1
        vd_active_line = None
        if vd_cur_track and 0 <= vd_active_idx < len(vd_cur_track.get("lines", [])):
            vd_active_line = vd_cur_track["lines"][vd_active_idx]

    if main_menu:
        add "title_art"
    add "gui/right_click_bg.png"

    use menu_page_title(_("エクストラ"), (1.0, 0.00))

    # 상단 4개 탭 (갤러리 · 다시보기 · 플로우 차트 · 드라마 CD)
    frame:
        style_prefix "extra_manager_mode"
        has hbox
        textbutton _("ギャラリー") action ShowMenu("extra", "gallery")
        textbutton _("リプレイ") action ShowMenu("extra", "replay")
        textbutton u"플로우 차트" action ShowMenu("f12_flowchart")
        textbutton f12_vd_tab_label() action F12VDSelected()

    # ---- 왼쪽 패널: 트랙 목록 + 수록 정보 + 음원 감지 상태 ----
    frame:
        pos (40, 98)
        xysize (240, 560)
        background Frame("gui/frame.png", 4, 4)
        padding (0, 0)

        fixed:
            xysize (240, 560)

            text u"특전 드라마 CD" pos (16, 16) font "gui/fonts/NotoSerifCJKjp-Medium.otf" size 18 color "#ffffff"
            text u"Kickstarter Special" pos (16, 43) font "gui/fonts/NotoSansCJKjp-Light.otf" size 11 color F12_VD_GOLD
            add Solid("#ffffff24", xsize=208, ysize=1) pos (16, 66)

            for vd_ti, vd_tr in enumerate(vd_tracks):
                $ vd_tid = vd_tr["id"]
                $ vd_selected = (sel_view == vd_tid)
                $ vd_playing_it = (_F12VDState.playing_track == vd_tid)
                $ vd_tr_dur = f12_vd_fmt_time(f12_vd_duration(vd_tid))
                $ vd_tr_hint = f12_vd_track_cast_hint(vd_tid)
                $ vd_tr_locked = (vd_tid == 3 and not vd_t3_open)

                button:
                    pos (8, 78 + vd_ti * 78)
                    xysize (224, 70)
                    background (Solid("#3d3522aa") if vd_selected else Solid("#ffffff08"))
                    hover_background Solid("#74040488")
                    padding (0, 0)
                    action [SetScreenVariable("sel_view", vd_tid), Function(vd_script_adj.change, 0.0)]

                    fixed:
                        xysize (224, 70)
                        if vd_selected:
                            add Solid(F12_VD_GOLD, xsize=3, ysize=70) pos (0, 0)

                        text (u"TRACK %02d" % vd_tid) pos (12, 8) font "gui/fonts/NotoSansCJKjp-Medium.otf" size 10 color (F12_VD_GOLD if (vd_selected or vd_playing_it) else "#9a9a9a")
                        if vd_playing_it:
                            text (u"♪ " + vd_tr_dur) xanchor 1.0 pos (212, 8) font "gui/fonts/NotoSansCJKjp-Medium.otf" size 10 color F12_VD_GOLD
                        else:
                            text vd_tr_dur xanchor 1.0 pos (212, 8) font "gui/fonts/NotoSansCJKjp-Light.otf" size 10 color "#8a8a8a"

                        text f12_vd_esc(vd_tr["title_ko"]) pos (12, 25) font "gui/fonts/NotoSerifCJKjp-Medium.otf" size 15 color ("#ffffff" if vd_selected else "#e0e0e0")
                        text vd_tr_hint pos (12, 49) font "gui/fonts/NotoSansCJKjp-Light.otf" size 11 color ("#d87a6a" if vd_tr_locked else "#9f9f9f")

            add Solid("#ffffff24", xsize=208, ysize=1) pos (16, 320)

            button:
                pos (8, 332)
                xysize (224, 56)
                background (Solid("#3d3522aa") if sel_view == "booklet" else Solid("#ffffff08"))
                hover_background Solid("#74040488")
                padding (0, 0)
                action [SetScreenVariable("sel_view", "booklet"), Function(vd_booklet_adj.change, 0.0)]

                fixed:
                    xysize (224, 56)
                    if sel_view == "booklet":
                        add Solid(F12_VD_GOLD, xsize=3, ysize=56) pos (0, 0)

                    text u"수록 정보 · 출연진" pos (12, 10) font "gui/fonts/NotoSerifCJKjp-Medium.otf" size 14 color ("#ffffff" if sel_view == "booklet" else "#e0e0e0")
                    text u"캐스트 · 스태프 · 음원 안내" pos (12, 33) font "gui/fonts/NotoSansCJKjp-Light.otf" size 10 color "#9a9a9a"

            # 하단 음원 감지 상태 카드
            frame:
                pos (8, 434)
                xysize (224, 114)
                background Solid("#111116cc")
                padding (12, 10)

                vbox:
                    spacing 5
                    if vd_any_audio:
                        hbox:
                            spacing 6
                            text u"●" font "gui/fonts/NotoSansCJKjp-Regular.otf" size 11 color F12_VD_GOLD yoffset 1
                            text u"특전 음원 연결됨" font "gui/fonts/NotoSansCJKjp-Medium.otf" size 12 color F12_VD_GOLD
                        text (u"%d / 3 트랙 음성 재생 가능" % vd_audio_cnt) font "gui/fonts/NotoSansCJKjp-Light.otf" size 11 color "#cccccc"
                        text u"대사를 클릭해 바로 재생" font "gui/fonts/NotoSansCJKjp-Light.otf" size 10 color "#8e8e8e"
                    else:
                        hbox:
                            spacing 6
                            text u"○" font "gui/fonts/NotoSansCJKjp-Regular.otf" size 11 color "#9a9a9a" yoffset 1
                            text u"대본 열람 모드" font "gui/fonts/NotoSansCJKjp-Medium.otf" size 12 color "#d8d8d8"
                        text u"로컬 특전 음원 미감지" font "gui/fonts/NotoSansCJKjp-Light.otf" size 11 color "#9a9a9a"
                        text u"전 트랙 한국어 대본 열람 가능" font "gui/fonts/NotoSansCJKjp-Light.otf" size 10 color "#7f7f7f"

                    null height 2
                    button:
                        xysize (200, 28)
                        background Frame("gui/tab_idle.png", 4, 4)
                        hover_background Frame("gui/tab_hover.png", 4, 4)
                        action Function(f12_vd_rescan)
                        text u"음원 다시 확인" align (0.5, 0.5) font "gui/fonts/NotoSansCJKjp-Regular.otf" size 12 color "#ffffff"

    # ---- 오른쪽 패널: 수록 정보 / 스포일러 보호 / 대본 + 플레이어 ----
    frame:
        pos (295, 98)
        xysize (945, 560)
        background Frame("gui/frame.png", 4, 4)
        padding (0, 0)

        fixed:
            xysize (945, 560)

            if sel_view == "booklet":
                # === 수록 정보 · 출연진 뷰 ===
                text u"수록 정보 · 출연진" pos (20, 14) font "gui/fonts/NotoSerifCJKjp-Medium.otf" size 20 color "#ffffff"
                text u"Fatal Twelve Kickstarter Special Mini Voice Drama" xanchor 1.0 pos (925, 22) font "gui/fonts/NotoSansCJKjp-Light.otf" size 11 color F12_VD_GOLD
                add Solid("#ffffff24", xsize=905, ysize=1) pos (20, 48)

                viewport:
                    pos (20, 58)
                    xysize (905, 486)
                    yadjustment vd_booklet_adj
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    vscrollbar_unscrollable "hide"
                    vscrollbar_xsize 8
                    vscrollbar_base_bar Solid("#1a1a1e")
                    vscrollbar_thumb Solid("#8c7640")
                    vscrollbar_hover_thumb Solid("#d9b65c")

                    vbox:
                        spacing 16
                        xsize 886

                        # 트랙 목록 개요
                        vbox:
                            spacing 8
                            text u"◆ 수록 트랙" font "gui/fonts/NotoSerifCJKjp-Medium.otf" size 15 color F12_VD_GOLD
                            for vd_tr in vd_tracks:
                                $ vd_tr_locked = (vd_tr["id"] == 3 and not vd_t3_open)
                                frame:
                                    xsize 882
                                    background Solid("#ffffff08")
                                    padding (14, 10)
                                    vbox:
                                        spacing 4
                                        hbox:
                                            spacing 10
                                            text (u"TRACK %02d" % vd_tr["id"]) font "gui/fonts/NotoSansCJKjp-Medium.otf" size 12 color F12_VD_GOLD yoffset 2
                                            text f12_vd_esc(vd_tr["title_ko"]) font "gui/fonts/NotoSerifCJKjp-Medium.otf" size 15 color "#ffffff"
                                            text (u"(%s · %s)" % (f12_vd_esc(vd_tr["title_jp"]), f12_vd_fmt_time(f12_vd_duration(vd_tr["id"])))) font "gui/fonts/NotoSansCJKjp-Light.otf" size 12 color "#9a9a9a" yoffset 2
                                        if vd_tr_locked:
                                            text u"※ 진 엔딩(TRUE END) 이후 시점의 스포일러가 포함되어 있어 줄거리를 가렸습니다." font "gui/fonts/NotoSansCJKjp-Light.otf" size 12 color "#d87a6a"
                                        else:
                                            text f12_vd_esc(vd_tr.get("summary_ko", u"")) font "gui/fonts/NotoSansCJKjp-Regular.otf" size 13 color "#dcdcdc"

                        # 출연진
                        vbox:
                            spacing 8
                            text u"◆ 출연진 (CAST)" font "gui/fonts/NotoSerifCJKjp-Medium.otf" size 15 color F12_VD_GOLD
                            frame:
                                xsize 882
                                background Solid("#ffffff08")
                                padding (14, 10)
                                vbox:
                                    spacing 6
                                    for vd_c in vd_booklet.get("cast", []):
                                        $ vd_c_hide = (vd_c.get("spoiler", False) and not vd_t3_open)
                                        hbox:
                                            spacing 12
                                            if vd_c_hide:
                                                text u"？？？" xsize 240 font "gui/fonts/NotoSerifCJKjp-Light.otf" size 14 color "#d87a6a"
                                                text u"(진 엔딩 클리어 또는 특전 개방 시 공개)" font "gui/fonts/NotoSansCJKjp-Light.otf" size 12 color "#9a9a9a" yoffset 2
                                            else:
                                                text f12_vd_esc(vd_c["role_ko"]) xsize 240 font "gui/fonts/NotoSerifCJKjp-Medium.otf" size 14 color "#ffffff"
                                                text (u"CV. " + f12_vd_esc(vd_c["cv_ko"])) xsize 220 font "gui/fonts/NotoSansCJKjp-Regular.otf" size 13 color F12_VD_GOLD
                                                text (f12_vd_esc(vd_c["role_jp"]) + u" / " + f12_vd_esc(vd_c["cv_jp"])) font "gui/fonts/NotoSansCJKjp-Light.otf" size 11 color "#8e8e8e" yoffset 2

                        # 제작진
                        vbox:
                            spacing 8
                            text u"◆ 제작진 (STAFF)" font "gui/fonts/NotoSerifCJKjp-Medium.otf" size 15 color F12_VD_GOLD
                            frame:
                                xsize 882
                                background Solid("#ffffff08")
                                padding (14, 10)
                                vbox:
                                    spacing 5
                                    for vd_s in vd_booklet.get("staff", []):
                                        hbox:
                                            spacing 12
                                            text f12_vd_esc(vd_s["role_ko"]) xsize 240 font "gui/fonts/NotoSansCJKjp-Medium.otf" size 13 color "#cccccc"
                                            text f12_vd_esc(vd_s["name_ko"]) xsize 280 font "gui/fonts/NotoSansCJKjp-Regular.otf" size 13 color "#ffffff"
                                            if vd_s.get("name_jp") and vd_s.get("name_jp") != vd_s.get("name_ko"):
                                                text f12_vd_esc(vd_s["name_jp"]) font "gui/fonts/NotoSansCJKjp-Light.otf" size 11 color "#8a8a8a" yoffset 1

                        # 음원 연동 안내
                        vbox:
                            spacing 8
                            text u"◆ 특전 음원 연동 안내" font "gui/fonts/NotoSerifCJKjp-Medium.otf" size 15 color F12_VD_GOLD
                            frame:
                                xsize 882
                                background Solid("#1a1710cc")
                                padding (14, 12)
                                vbox:
                                    spacing 6
                                    text u"한국어 패치에는 저작권 보호를 위해 드라마 CD 음원(.wav)이 포함되지 않습니다." font "gui/fonts/NotoSansCJKjp-Regular.otf" size 13 color "#e8dcbe"
                                    text u"공식 Steam DLC 또는 Kickstarter 특전 WAV 파일(01~03.wav)을 아래 폴더에 두면 자동으로 인식하여 음성 재생과 실시간 자막이 활성화됩니다." font "gui/fonts/NotoSansCJKjp-Light.otf" size 12 color "#cccccc"
                                    text u"권장 경로: <게임 폴더>/DLC/Fatal Twelve Mini Voice Drama/WAV" font "gui/fonts/NotoSansCJKjp-Medium.otf" size 12 color F12_VD_GOLD
                                    text (u"현재 감지 상태: " + (f12_vd_short_wav_dir() if vd_any_audio else u"미감지 (대본 열람 모드)")) font "gui/fonts/NotoSansCJKjp-Light.otf" size 12 color ("#a7d898" if vd_any_audio else "#9a9a9a")

                        null height 12

            elif vd_cur_track is not None and vd_cur_track.get("spoiler", False) and not vd_t3_open:
                # === 트랙 3 진 엔딩 스포일러 보호 게이트 ===
                text (u"TRACK %02d" % vd_cur_track["id"]) pos (20, 16) font "gui/fonts/NotoSansCJKjp-Medium.otf" size 12 color F12_VD_GOLD
                text f12_vd_esc(vd_cur_track["title_ko"]) pos (92, 11) font "gui/fonts/NotoSerifCJKjp-Medium.otf" size 20 color "#ffffff"
                add Solid("#ffffff24", xsize=905, ysize=1) pos (20, 48)

                frame:
                    align (0.5, 0.52)
                    xysize (640, 260)
                    background Solid("#140d0de8")
                    padding (32, 28)

                    vbox:
                        align (0.5, 0.5)
                        spacing 14
                        text u"진 엔딩(TRUE END) 스포일러 주의" xalign 0.5 font "gui/fonts/NotoSerifCJKjp-Medium.otf" size 21 color "#e87e70"
                        add Solid("#c0392b88", xsize=320, ysize=1) xalign 0.5
                        text u"트랙 3 〈선물〉은 본편 진 엔딩 이후의 비화를 다루고 있어\n핵심 등장인물과 결말에 대한 스포일러가 포함되어 있습니다." xalign 0.5 text_align 0.5 font "gui/fonts/NotoSansCJKjp-Regular.otf" size 14 color "#e6e6e6"
                        text u"본편 진 엔딩을 클리어하거나 환경 설정에서 「특전 개방」을 켜면 자동으로 열립니다." xalign 0.5 text_align 0.5 font "gui/fonts/NotoSansCJKjp-Light.otf" size 12 color "#a0a0a0"
                        null height 6
                        button:
                            xalign 0.5
                            xysize (260, 38)
                            background Frame("gui/tab_idle.png", 4, 4)
                            hover_background Frame("gui/tab_hover.png", 4, 4)
                            id "f12_vd_spoiler_unlock_btn"
                            action Function(f12_vd_ack_spoiler)
                            text u"스포일러를 감수하고 열람하기" align (0.5, 0.5) font "gui/fonts/NotoSansCJKjp-Medium.otf" size 13 color F12_VD_GOLD

            elif vd_cur_track is not None:
                # === 트랙 대본 (+ 음원 감지 시 플레이어) 뷰 ===
                # 헤더 영역 (y=0..48)
                hbox:
                    pos (20, 11)
                    spacing 12
                    text (u"TRACK %02d" % vd_cur_track["id"]) font "gui/fonts/NotoSansCJKjp-Medium.otf" size 12 color F12_VD_GOLD yoffset 7
                    text f12_vd_esc(vd_cur_track["title_ko"]) font "gui/fonts/NotoSerifCJKjp-Medium.otf" size 20 color "#ffffff"
                    text f12_vd_esc(vd_cur_track["title_jp"]) font "gui/fonts/NotoSansCJKjp-Light.otf" size 12 color "#9a9a9a" yoffset 8

                hbox:
                    xanchor 1.0
                    pos (925, 11)
                    spacing 8

                    if vd_track_has_audio:
                        button:
                            xysize (126, 28)
                            background Frame("gui/tab_selected.png" if _F12VDState.auto_follow else "gui/tab_idle.png", 4, 4)
                            hover_background Frame("gui/tab_hover.png", 4, 4)
                            action Function(f12_vd_toggle_follow)
                            text (u"자동 추적 켜짐" if _F12VDState.auto_follow else u"자동 추적 꺼짐") align (0.5, 0.5) font "gui/fonts/NotoSansCJKjp-Regular.otf" size 12 color (F12_VD_GOLD if _F12VDState.auto_follow else "#cccccc")

                    button:
                        xysize (104, 28)
                        background Frame("gui/tab_selected.png" if _F12VDState.show_jp else "gui/tab_idle.png", 4, 4)
                        hover_background Frame("gui/tab_hover.png", 4, 4)
                        id "f12_vd_jp_toggle"
                        action Function(f12_vd_toggle_jp)
                        text (u"원문 병기" if _F12VDState.show_jp else u"한국어만") align (0.5, 0.5) font "gui/fonts/NotoSansCJKjp-Regular.otf" size 12 color (F12_VD_GOLD if _F12VDState.show_jp else "#ffffff")

                add Solid("#ffffff24", xsize=905, ysize=1) pos (20, 48)

                if not vd_track_has_audio:
                    # === Mode A: 대본 열람 모드 안내 배너 ===
                    frame:
                        pos (20, 56)
                        xysize (905, 50)
                        background Solid("#1d180ee8")
                        padding (0, 0)

                        fixed:
                            xysize (905, 50)
                            add Solid(F12_VD_GOLD, xsize=3, ysize=50) pos (0, 0)
                            text u"대본 열람 모드 — 게임 폴더(DLC/Fatal Twelve Mini Voice Drama/WAV)에 특전 음원이 있으면\n음성 재생과 실시간 자막이 활성화됩니다." pos (14, 8) font "gui/fonts/NotoSansCJKjp-Regular.otf" size 12 color "#e6d8b3"
                            button:
                                pos (796, 10)
                                xysize (96, 30)
                                background Frame("gui/tab_idle.png", 4, 4)
                                hover_background Frame("gui/tab_hover.png", 4, 4)
                                action Function(f12_vd_rescan)
                                text u"다시 확인" align (0.5, 0.5) font "gui/fonts/NotoSansCJKjp-Regular.otf" size 12 color "#ffffff"

                    $ vd_vp_y = 116
                    $ vd_vp_h = 430
                else:
                    # === Mode B: 음성 플레이어 + 실시간 자막 카드 ===
                    frame:
                        pos (20, 56)
                        xysize (905, 76)
                        background Solid("#121218ee")
                        padding (0, 0)

                        fixed:
                            xysize (905, 76)
                            add Solid("#d9b65c55", xsize=905, ysize=1) pos (0, 0)
                            add Solid("#d9b65c55", xsize=905, ysize=1) pos (0, 75)

                            hbox:
                                pos (14, 10)
                                spacing 8

                                button:
                                    xysize (106, 28)
                                    background Frame("gui/tab_selected.png" if vd_is_running else "gui/tab_idle.png", 4, 4)
                                    hover_background Frame("gui/tab_hover.png", 4, 4)
                                    id "f12_vd_play_btn"
                                    action Function(f12_vd_toggle_play, sel_view)
                                    text (u"‖ 일시정지" if vd_is_running else u"▶ 재생") align (0.5, 0.5) font "gui/fonts/NotoSansCJKjp-Medium.otf" size 12 color (F12_VD_GOLD if vd_is_running else "#ffffff")

                                button:
                                    xysize (72, 28)
                                    background Frame("gui/tab_idle.png", 4, 4)
                                    hover_background Frame("gui/tab_hover.png", 4, 4)
                                    sensitive vd_is_playing_this
                                    action Function(f12_vd_stop, True)
                                    text u"■ 정지" align (0.5, 0.5) font "gui/fonts/NotoSansCJKjp-Regular.otf" size 12 color ("#ffffff" if vd_is_playing_this else "#666666")

                                button:
                                    xysize (76, 28)
                                    background Frame("gui/tab_idle.png", 4, 4)
                                    hover_background Frame("gui/tab_hover.png", 4, 4)
                                    action Function(f12_vd_seek_rel, sel_view, -10.0)
                                    text u"◀ -10초" align (0.5, 0.5) font "gui/fonts/NotoSansCJKjp-Regular.otf" size 12 color "#dcdcdc"

                                button:
                                    xysize (76, 28)
                                    background Frame("gui/tab_idle.png", 4, 4)
                                    hover_background Frame("gui/tab_hover.png", 4, 4)
                                    action Function(f12_vd_seek_rel, sel_view, 10.0)
                                    text u"+10초 ▶" align (0.5, 0.5) font "gui/fonts/NotoSansCJKjp-Regular.otf" size 12 color "#dcdcdc"

                            text (u"%s  /  %s" % (f12_vd_fmt_time(vd_pos), f12_vd_fmt_time(vd_dur))) xanchor 1.0 pos (890, 14) font "gui/fonts/NotoSansCJKjp-Medium.otf" size 14 color F12_VD_GOLD

                            # 클릭·드래그 탐색 시크바
                            bar:
                                pos (14, 50)
                                xysize (877, 14)
                                value F12VDSeekValue(sel_view)
                                left_bar Solid("#d9b65c")
                                right_bar Solid("#2d2d34")
                                thumb Solid("#f6e4b2", xsize=10, ysize=16)
                                thumb_offset 5

                    # 실시간 자막 하이라이트 박스
                    frame:
                        pos (20, 138)
                        xysize (905, 76)
                        background Solid("#1c170df0")
                        padding (0, 0)

                        fixed:
                            xysize (905, 76)
                            add Solid(F12_VD_GOLD, xsize=4, ysize=76) pos (0, 0)
                            if vd_active_line is not None:
                                $ vd_sp_ko = vd_active_line.get("speaker_ko", u"")
                                $ vd_sub_txt = vd_active_line.get("text_ko", u"")
                                $ vd_sub_sz = 13 if len(vd_sub_txt) > 90 else 14
                                hbox:
                                    pos (16, 7)
                                    spacing 10
                                    text (f12_vd_esc(vd_sp_ko) if vd_sp_ko else u"지문 · 연출") font "gui/fonts/NotoSerifCJKjp-Medium.otf" size 13 color F12_VD_GOLD
                                    text (u"[[%s]" % f12_vd_fmt_time(vd_active_line.get("start_sec", 0.0))) font "gui/fonts/NotoSansCJKjp-Light.otf" size 11 color "#a6956a" yoffset 2
                                text f12_vd_esc(vd_sub_txt) pos (16, 28) xsize 872 font "gui/fonts/NotoSansCJKjp-Regular.otf" size vd_sub_sz color "#ffffff"
                            else:
                                text u"실시간 자막 대기 중" pos (16, 12) font "gui/fonts/NotoSerifCJKjp-Medium.otf" size 13 color F12_VD_GOLD
                                text u"「▶ 재생」을 누르거나 아래 대사를 클릭하면 해당 시점부터 음성이 재생되며 자막이 자동으로 추적됩니다." pos (16, 36) xsize 872 font "gui/fonts/NotoSansCJKjp-Light.otf" size 13 color "#c8c2b4"

                    $ vd_vp_y = 222
                    $ vd_vp_h = 324

                # === 스크롤 대본 뷰포트 ===
                viewport:
                    pos (20, vd_vp_y)
                    xysize (905, vd_vp_h)
                    yadjustment vd_script_adj
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    vscrollbar_unscrollable "hide"
                    vscrollbar_xsize 8
                    vscrollbar_base_bar Solid("#1a1a1e")
                    vscrollbar_thumb Solid("#8c7640")
                    vscrollbar_hover_thumb Solid("#d9b65c")

                    vbox:
                        spacing 3
                        xsize 888

                        for vd_li, vd_ln in enumerate(vd_cur_track.get("lines", [])):
                            $ vd_is_active = (vd_li == vd_active_idx)
                            $ vd_sp_ko = vd_ln.get("speaker_ko", u"")
                            $ vd_is_stage = (not vd_sp_ko)
                            $ vd_row_bg = Solid(F12_VD_GOLD_BG) if vd_is_active else (Solid("#ffffff07") if (vd_li % 2 == 0) else None)

                            button:
                                xsize 886
                                background vd_row_bg
                                hover_background (Solid("#74040477") if vd_track_has_audio else Solid("#ffffff12"))
                                xpadding 10
                                ypadding 6
                                if vd_track_has_audio:
                                    action Function(f12_vd_play, sel_view, vd_ln.get("start_sec", 0.0), True)
                                else:
                                    action NullAction()

                                hbox:
                                    spacing 10
                                    xsize 866

                                    # 타임스탬프 + 화자 칼럼
                                    vbox:
                                        xsize 128
                                        spacing 1
                                        hbox:
                                            spacing 5
                                            if vd_is_active:
                                                text u"▶" font "gui/fonts/NotoSansCJKjp-Regular.otf" size 10 color F12_VD_GOLD yoffset 2
                                            text f12_vd_fmt_time(vd_ln.get("start_sec", 0.0)) font "gui/fonts/NotoSansCJKjp-Light.otf" size 10 color (F12_VD_GOLD if vd_is_active else "#7a7a7a")
                                        if vd_is_stage:
                                            text u"지문" font "gui/fonts/NotoSansCJKjp-Light.otf" size 12 color ("#e6c46a" if vd_is_active else "#8d8677")
                                        else:
                                            text f12_vd_esc(vd_sp_ko) font "gui/fonts/NotoSerifCJKjp-Medium.otf" size 13 color (F12_VD_GOLD if vd_is_active else "#e0cfa0")

                                    # 대사 칼럼
                                    vbox:
                                        xsize 726
                                        spacing 3
                                        text f12_vd_esc(vd_ln.get("text_ko", u"")) font ("gui/fonts/NotoSansCJKjp-Light.otf" if vd_is_stage else "gui/fonts/NotoSansCJKjp-Regular.otf") size 14 color ("#fff2cc" if vd_is_active else ("#b9b2a4" if vd_is_stage else "#f2f2f2"))
                                        if _F12VDState.show_jp and vd_ln.get("text_jp"):
                                            text f12_vd_esc(vd_ln.get("text_jp", u"")) font "gui/fonts/NotoSansCJKjp-Light.otf" size 12 color ("#ccb98a" if vd_is_active else "#8e8e94")

                        null height 10

    use menu_navigation(config.menu_navigation_align)

    if _F12VDState.playing_track is not None and not _F12VDState.paused:
        timer 0.25 repeat True action Function(f12_vd_tick, sel_view, vd_script_adj)

    on "hide" action Function(f12_vd_on_leave)
    on "replaced" action Function(f12_vd_on_leave)
