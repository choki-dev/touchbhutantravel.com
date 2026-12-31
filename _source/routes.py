"""Route maps on the tour pages. PLACES: longitude, latitude, side its name sits on ('' = dot only). Trek camps are approximate.
ROUTE: where each day ends, in order, after the starting place. a>b = through a to b, ~ = on foot, * = travels back, no line drawn."""
PLACES = {
 "Phuentsholing":(89.39,26.86,"r"),"Paro":(89.42,27.43,"l"),"Thimphu":(89.64,27.47,"br"),"Punakha":(89.86,27.59,"t"),"Haa":(89.28,27.39,"bl"),"Phobjikha":(90.18,27.45,"b"),"Trongsa":(90.51,27.50,"b"),"Bumthang":(90.75,27.55,"tl"),
 "Tang":(90.87,27.61,"r"),"Ura":(90.91,27.47,"r"),"Sengor":(91.02,27.37,"b"),"Mongar":(91.24,27.27,"b"),"Trashigang":(91.55,27.33,"t"),"Wamrong":(91.55,27.13,"l"),"Samdrup Jongkhar":(91.50,26.81,"l"),"Gelephu":(90.49,26.88,"l"),
 "Zhemgang":(90.66,27.22,"r"),"Tsirang":(90.12,27.00,"l"),"Tingtibi":(90.70,27.14,"r"),"Panbang":(90.97,26.87,"t"),"Gasa":(89.73,27.91,"r"),"Shana":(89.33,27.57,"l"),"Genekha":(89.60,27.32,"l"),"Chamgang":(89.67,27.42,"r"),
 "Jela Dzong":(89.46,27.46,""),"Jangchulakha":(89.49,27.51,"l"),"Jimilang Tsho":(89.53,27.54,""),"Simkota Lake":(89.56,27.53,"t"),"Phajoding":(89.60,27.50,""),"Gur":(89.64,27.28,""),"Labatama":(89.71,27.24,"r"),"Panka":(89.73,27.32,"r"),
 "Womji":(89.22,27.42,""),"Tshonapata":(89.13,27.38,"l"),"Tsojo":(89.19,27.34,""),
 "Thangthangka":(89.31,27.67,""),"Jangothang":(89.34,27.77,"l"),"Lingshi":(89.44,27.87,"l"),"Shodu":(89.50,27.79,"r"),"Barshong":(89.54,27.70,"r"),"Chebisa":(89.50,27.91,""),"Shomuthang":(89.55,27.95,""),"Robluthang":(89.59,27.99,""),"Limithang":(89.63,28.03,""),"Laya":(89.69,28.06,"t"),
 "Rodophu":(89.78,28.04,""),"Narithang":(89.85,28.05,""),"Tarina":(89.92,28.06,""),"Woche":(89.99,28.04,""),"Lhedi":(90.08,28.03,""),"Thanza":(90.20,28.06,"t"),"Tshorim":(90.27,28.00,""),"Geshe Woma":(90.34,27.95,""),"Warathang":(90.41,27.90,""),"Dur Tshachu":(90.50,27.85,"r"),"Tshochenchen":(90.60,27.76,""),"Dur":(90.68,27.66,"r"),
 "Ngopa":(89.35,27.35,""),"Damchenang":(89.43,27.35,""),"Tsalunang":(89.54,27.41,""),"Hongtsho":(89.71,27.48,""),"Thinleygang":(89.79,27.54,""),"Lingmukha":(89.91,27.56,""),"Samtengang":(89.98,27.54,""),"Razawo":(90.08,27.53,""),"Longtey":(90.23,27.53,""),"Chendebji":(90.35,27.49,""),"Kewathang":(90.57,27.51,""),"Geytsa":(90.67,27.51,""),
 "Phomdrong":(90.83,27.51,""),"Gayzamchu":(90.96,27.42,""),"Latongla":(91.08,27.32,""),"Lingmithang":(91.16,27.26,""),"Korila":(91.31,27.28,""),"Sherizampa":(91.38,27.28,""),"Drametse":(91.42,27.34,""),"Gongthung":(91.48,27.36,""),
}
# names moved on single maps, where the usual side is crowded
_haa = {"Paro":"t"}
SIDES = {"nub-tshonapata-trek":{"Haa":"t","Paro":"t","Tshonapata":"t"},"bhutan-freedom-cycling":{"Paro":"r"},"hidden-bike-trails-of-the-himalayas":_haa,"motorcycle-grand-tour":{**_haa,"Trongsa":"b"},"dagala-thousand-lakes-trek":{"Thimphu":"l"},
 "great-bhutan-bicycle-journey":{**_haa,"Thimphu":"b","Punakha":"t","Sengor":"","Ura":"","Phobjikha":"b","Wamrong":"r","Trongsa":"br","Bumthang":"tl"},"trans-bhutan-trail":{**_haa,"Thimphu":"b","Sengor":"","Bumthang":"tl"},
 "snow-leopard-trek":{"Punakha":"r"},"wanderlust-bhutan":{"Punakha":"r","Trongsa":"b"},"fly-fishing-tour":{"Trongsa":"t"},"bird-watching-tour":{"Trongsa":"bl"},"snowman-trek":{"Bumthang":"r"}}
# bends in the roads, not shown as stops
BENDS = {"chuzom":(89.55,27.32),"chukha":(89.55,27.10),"gedu":(89.50,26.93),"haachu":(89.42,27.27),"dochula":(89.75,27.49),"wangdue":(89.90,27.49),"nobding":(90.10,27.51),"pelela":(90.21,27.53),"yutongla":(90.62,27.52),"dodena":(89.64,27.60)}
ROADS_ = [("Phuentsholing","gedu"),("gedu","chukha"),("chukha","chuzom"),("chuzom","Paro"),("chuzom","Thimphu"),("Paro","Haa"),("Haa","haachu"),("haachu","chuzom"),("Thimphu","dochula"),("dochula","Punakha"),("Punakha","wangdue"),("dochula","wangdue"),("wangdue","nobding"),("nobding","Phobjikha"),("nobding","pelela"),("Phobjikha","pelela"),("pelela","Trongsa"),
 ("Trongsa","yutongla"),("yutongla","Bumthang"),("Bumthang","Tang"),("Bumthang","Ura"),("Ura","Sengor"),("Sengor","Mongar"),("Mongar","Trashigang"),("Trashigang","Wamrong"),("Wamrong","Samdrup Jongkhar"),("Trongsa","Zhemgang"),("Zhemgang","Tingtibi"),("Tingtibi","Gelephu"),("Tingtibi","Panbang"),("Gelephu","Tsirang"),("Tsirang","wangdue"),
 ("Punakha","Gasa"),("Paro","Shana"),("chuzom","Genekha"),("Chamgang","Thimphu"),("dodena","Thimphu"),("Dur","Bumthang")]
_jomo = "Paro Paro Shana>~Thangthangka ~Jangothang Jangothang ~Lingshi "; _laya = "~Chebisa ~Shomuthang ~Robluthang ~Limithang ~Laya "
ROUTE = {
 "6-day-happiness-tour":"Phuentsholing | Thimphu Thimphu Punakha Paro Paro Phuentsholing",
 "7-day-cultural-tour":"Paro | Thimphu Thimphu Punakha Paro Paro Paro Paro",
 "9-day-cultural-tour":"Paro | Thimphu Thimphu Punakha Punakha Phobjikha>Bumthang Tang>Bumthang Punakha Paro Paro",
 "10-day-cultural-tour":"Paro | Thimphu Thimphu Punakha Punakha Phobjikha Bumthang Tang>Bumthang Paro Paro Paro",
 "13-day-cultural-tour":"Paro | Thimphu Thimphu Thimphu Punakha Punakha Phobjikha Bumthang Tang>Bumthang Paro Haa Paro Paro Paro",
 "druk-path-trek":"Paro | Paro Paro ~Jangchulakha ~Jimilang_Tsho ~Simkota_Lake ~Phajoding>~Thimphu Thimphu Punakha Paro Paro",
 "dagala-thousand-lakes-trek":"Paro | Paro Paro Genekha>~Gur ~Labatama Labatama ~Panka ~Chamgang>Thimphu Thimphu Punakha Paro Paro",
 "nub-tshonapata-trek":"Paro | Paro Paro Paro Haa>~Womji ~Tshonapata Tshonapata ~Tsojo ~Haa>Paro Thimphu Punakha Paro Paro",
 "jomolhari-trek":"Paro | "+_jomo+"~Shodu ~Barshong>~dodena>Thimphu Thimphu Punakha Punakha Paro Paro",
 "snow-leopard-trek":"Paro | "+_jomo+_laya+"~Gasa>Punakha Paro Paro",
 "snowman-trek":"Paro | Paro Paro Paro Shana>~Thangthangka ~Jangothang Jangothang ~Lingshi "+_laya+"Laya ~Rodophu ~Narithang ~Tarina ~Woche ~Lhedi ~Thanza Thanza ~Tshorim ~Geshe_Woma ~Warathang ~Dur_Tshachu ~Tshochenchen ~Dur Bumthang Phobjikha Punakha Paro Paro",
 "trans-bhutan-trail":"Paro | Paro ~Haa Haa ~Ngopa ~Damchenang ~Tsalunang ~Thimphu ~Hongtsho ~Thinleygang ~Punakha ~Lingmukha ~Samtengang ~Razawo ~Longtey ~Chendebji ~Trongsa>~Kewathang ~Geytsa ~Bumthang Bumthang ~Phomdrong ~Ura ~Gayzamchu ~Sengor ~Latongla ~Lingmithang ~Mongar ~Korila ~Sherizampa ~Drametse ~Gongthung ~Trashigang *Paro Paro Paro",
 "short-hikes-in-bhutan":"Paro | Paro Thimphu Thimphu Punakha Punakha Phobjikha Paro Haa Haa Haa Paro Paro Paro Paro",
 "wanderlust-bhutan":"Paro | Paro Paro Paro Paro Paro Shana>~Thangthangka ~Jangothang Jangothang ~Lingshi "+_laya+"Laya ~Gasa Punakha Punakha Punakha Phobjikha Phobjikha Trongsa Bumthang Tang>Bumthang Ura>Bumthang Thimphu Thimphu Thimphu Paro Paro",
 "bhutan-freedom-cycling":"Paro | Paro Paro Shana>Paro Haa Thimphu Punakha Phobjikha Phobjikha Trongsa Bumthang Paro Paro",
 "hidden-bike-trails-of-the-himalayas":"Paro | Paro Paro Haa Paro>Thimphu Thimphu Punakha Punakha Phobjikha Trongsa Bumthang Bumthang Paro Paro",
 "great-bhutan-bicycle-journey":"Paro | Paro Paro Paro Haa Thimphu Punakha Punakha Phobjikha Trongsa Bumthang Tang Ura Sengor Mongar Mongar Trashigang Trashigang Wamrong Samdrup_Jongkhar Samdrup_Jongkhar",
 "hidden-trails-of-himalayas":"Paro | Thimphu Thimphu Punakha Punakha Phobjikha Trongsa Bumthang Bumthang Paro Paro Paro Paro",
 "motorcycle-grand-tour":"Paro | Thimphu Phobjikha Trongsa>Bumthang Tang>Ura>Trongsa Panbang Panbang Gelephu Tsirang>Punakha Haa Paro Paro Paro",
 "bird-watching-tour":"Paro | Thimphu Thimphu Thimphu Punakha Punakha Phobjikha Trongsa Tingtibi Tingtibi Bumthang Bumthang Paro Paro Paro",
 "fly-fishing-tour":"Paro | Paro Paro Paro Thimphu Punakha Panbang Panbang Trongsa Phobjikha Paro Paro",
}
