# file name in _source/content, web address, title, group, days, level, best season, card text, main photo, card photo, gallery
T = [
 ("6 Day Happiness Tour","6-day-happiness-tour","6 day Happiness tour","culture",6,"","March to May, September to November","Thimphu, Punakha and Paro by road, with river rafting, a farmhouse dinner and Tiger's Nest.","punakha-valley","punakha-valley",["tigers-nest","chortens","rice-terraces"]),
 ("7 Day Cultural Tour","7-day-cultural-tour","7 day Cultural tour","culture",7,"","March to May, September to November","Thimphu, Punakha and Paro, finishing with the climb to Tiger's Nest.","punakha-jacaranda","punakha-jacaranda",["chortens","covered-bridge","food-spread"]),
 ("9 Days Cultural Tour","9-day-cultural-tour","9 day Cultural tour","culture",9,"","March to May, September to November","Add the wide glacial valley of Phobjikha and the temples of Bumthang.","monks-prayer","monks-prayer",["phobjikha","dochula-walk","rice-terraces"]),
 ("10 Day Cultural Tour","10-day-cultural-tour","10 day Cultural tour","culture",10,"","March to May, September to November","Further east to Bumthang, the spiritual heartland, and its 7th-century temples.","buckwheat","buckwheat",["bumthang","phobjikha-green","monk-dochula"]),
 ("13 Day Cultural Tour","13-day-cultural-tour","13 day Cultural tour","culture",13,"","March to May, September to November","The full sweep of west and central Bhutan, with hikes and a river rafting day.","dochula-snow","dochula-snow",["punakha-valley","bumthang","tigers-nest"]),
 ("Druk Path Trek","druk-path-trek","Druk Path Trek","trek",11,"3 out of 5","March to May, September to November","An old trading route over the ridges from Paro to Thimphu, past quiet mountain lakes.","ridge-view","ridge-view",["golden-lake","tent-sunrise","jomolhari-flags"]),
 ("Dagala Thousand Lakes Trek","dagala-thousand-lakes-trek","Dagala Thousand Lakes Trek","trek",11,"3.5 out of 5","March to May, September to November","Five days among high lakes, with views as far as Everest on a clear day.","golden-lake","golden-lake",["alpine-lake","yak-pompom","tent-night"]),
 ("Nub Tshonapata Trek","nub-tshonapata-trek","Nub Tshonapata Trek","trek",12,"3.5 out of 5","March to May, September to November","Haa's little-known trail to a turquoise lake wrapped in local legend.","alpine-lake","alpine-lake",["rhododendron","tent-sunrise","chorten-peaks"]),
 ("Jhomolhari Trek","jomolhari-trek","Jomolhari Trek","trek",13,"3.5 out of 5","March to May, September to November","Camp for two nights beneath sacred Jomolhari, then cross the high passes.","jomolhari-lake","jomolhari-lake",["jomolhari-flags","twin-lakes","yak-lakes"]),
 ("Snow Leopard Trek","snow-leopard-trek","Snow Leopard Trek","trek",14,"3.5 out of 5","April, May, September to November","133 km through Lingshi and Laya, home of Bhutan's highland herders.","pack-horses","pack-horses",["laya-women","snow-valley","yak-herder"]),
 ("Snowman Trek","snowman-trek","Snowman Trek","trek",29,"4.5 out of 5","September to October","Twelve high passes and remote Lunana. Widely called the hardest trek in the world.","caravan","caravan",["camp-snow","snow-valley","pack-horses"]),
 ("The Trans Bhutan Trail","trans-bhutan-trail","The Trans Bhutan Trail","trek",36,"3.5 out of 5","March to May, September to November","403 km on foot, west to east, on the route once walked by monks and messengers.","village-road","village-road",["dochula-walk","rice-terraces","harvest"]),
 ("Short Hikes In Bhutan","short-hikes-in-bhutan","Short hikes in Bhutan","hike",12,"Easy to medium","March to May, September to November","Walk by day and sleep in a proper bed. The best day hikes of the west.","couple-overlook","couple-overlook",["tigers-nest","window-clouds","phobjikha"]),
 ("Wanderlust","wanderlust-bhutan","Wanderlust","hike",30,"Easy to 3.5 out of 5","March to May, September to November","A month of hikes, highland trekking and festivals across west and central Bhutan.","hiker-rock","hiker-rock",["laya-women","clouds-sunset","highland-festival"]),
 ("Cycling","bhutan-freedom-cycling","Cycling","ride",12,"4 out of 5","March to May, September to November","Road cycling from the far west to Bumthang, with climbs to almost 4,000 metres.","cyclist-flags","cyclist-flags",["cyclists-pass","bikes-wall","food-table"]),
 ("Hidden Bike Trails of the Himalayas","hidden-bike-trails-of-the-himalayas","Hidden Bike Trails of the Himalayas","ride",13,"Intermediate","March to May, September to November","Off-road biking through high passes, hidden valleys, ancient monasteries and charming villages.","mtb-trail","mtb-trail",["cyclist-yaks","bikes-wall","tigers-nest"]),
 ("The Great Bhutan Bicycle Journey","great-bhutan-bicycle-journey","The Great Bhutan Bicycle Journey","ride",20,"4 out of 5","On request","West to east across the whole country by road, from Paro and Haa to Trashigang, then out through Assam.","cyclist-clouds","cyclist-clouds",["cyclist-bridge","cyclists-climb","biker-valley"]),
 ("Hidden Trails of Himalaya","hidden-trails-of-himalayas","The Hidden Trails of Himalayas","ride",12,"","On request","Singletrack riding for bikers, with walks and visits each day for companions who do not ride.","biker-valley","bikers-hills",["biker-open","bikers-flags","tigers-nest"]),
 ("Motor Cycle Grand Tour","motorcycle-grand-tour","Motorcycle Grand Tour","ride",11,"","March to May, September to November","1,100 km of mountain bends, from high passes to the subtropical south.","motorbike-road","motorbike-road",["motorbike-bend","motorbikes-chorten","phobjikha-green"]),
 ("Bird Watching","bird-watching-tour","Bird watching","special",14,"","On request","Over 700 species, and black-necked cranes in Phobjikha each winter.","sunbird","sunbird",["pheasant","cranes","vulture"]),
 ("fly Fishing Tour","fly-fishing-tour","Fly fishing","special",13,"","On request","Pursue the legendary Himalayan golden mahseer on the rivers of the south.","river-peak","mahseer",["mahseer","covered-bridge","punakha-valley"]),
]
# Line under each tour name in the documents.
TAG = {
 "10-day-cultural-tour":"Cultural sightseeing tour","13-day-cultural-tour":"Cultural sightseeing tour","bhutan-freedom-cycling":"Bhutan freedom adventure","dagala-thousand-lakes-trek":"For those who would like a shorter trek",
 "druk-path-trek":"Heart of the Himalayas","jomolhari-trek":"Himalayan paradise","nub-tshonapata-trek":"Haa wonderland","snow-leopard-trek":"For the adventurous nature lovers","snowman-trek":"The trek of treks","trans-bhutan-trail":"The walk of all walks",
 "motorcycle-grand-tour":"Painting Roads Tour: exploring Bhutan on a motorbike","short-hikes-in-bhutan":"A combination of short hikes","wanderlust-bhutan":"Hiking around Bhutan, a tapestry of short hikes",
 "hidden-trails-of-himalayas":"Off-road biking, cultural encounters and Himalayan adventure","great-bhutan-bicycle-journey":"West to east Bhutan and Assam, India",
}
# Days on foot, shown under "At a glance".
TREKDAYS = {"druk-path-trek":"5 days","jomolhari-trek":"6 days, with a rest day","nub-tshonapata-trek":"5 days, with a rest day","dagala-thousand-lakes-trek":"5 days, with a rest day","snow-leopard-trek":"10 days, with a rest day","snowman-trek":"22 days, with 2 rest days","trans-bhutan-trail":"27 days, with 2 or 3 rest days"}
# Photos that were inside the Word documents (assets/img/docs): page -> (file, description)
DOCPICS = {'motorcycle-grand-tour': [('motorcycle-1', 'Motorcyclists riding a mountain road'), ('motorcycle-3', 'The chortens of Dochu La under snow'), ('motorcycle-4', 'Tall prayer flags above the Gangtey valley'), ('motorcycle-5', 'A walker in a yellow jacket facing a line of snow peaks')],
 'wanderlust-bhutan': [('wanderlust-1', 'A hiker resting above a camp on a green ridge'), ('wanderlust-2', 'Snow peaks above a camp in the clouds'), ('wanderlust-3', 'A stone village in a high valley'), ('wanderlust-4', 'Punakha Dzong behind flowering trees'), ('wanderlust-5', 'A farmhouse on a green hillside'), ('wanderlust-6', 'Tashichho Dzong in the Thimphu valley')],
 'hidden-trails-of-himalayas': [('trails-1', 'Riders in front of Punakha Dzong'), ('trails-2', 'Two riders on a trail beneath prayer flags'), ('trails-3', 'Riders resting on a hill above the Paro valley'), ('trails-4', 'Mountain bikers looking over terraced hills'), ('trails-5', 'A rider on the bare ridges of a high valley'), ('trails-7', 'A forest trail with a Keep Green sign'), ('trails-8', 'A plane on the runway at Paro airport'), ('trails-9', 'Paro Dzong below snow peaks'), ('trails-10', 'A dzong and village under pink clouds'), ('trails-12', 'A line of snow peaks above the forest'), ('trails-13', 'Low cloud over green farmland')]}
# Extra lines from the tour documents, shown under "About this journey".
NOTES = {
 "snowman-trek": ["A maximum of only 50 people do this trek every year, a number far less than those summitting Mount Everest.","To bring down the cost, a minimum group size of 4 is recommended."],
 "snow-leopard-trek": ["This trek is open during April, May, September, October and November."],
 "bhutan-freedom-cycling": ["Leading the way will be your expert guide, one of the few certified cycling guides recognised by the Department of Tourism."],
}
# Route maps: page -> (picture in assets/img, description, line under the map)
_snow = "The Snowman route from Shana to Dur village, with camps, passes, altitudes and daily distances."
MAPS = {
 "snowman-trek": ("map-snowman","Map of the Snowman trek from Shana in Paro through Laya and Lunana to Dur village in Bumthang",_snow),
 "snow-leopard-trek": ("map-snowman","Map of the Snowman trek, which the Snow Leopard trek follows for more than half its length",_snow+" The Snow Leopard trek covers more than half of it."),
 "wanderlust-bhutan": ("map-snow-leopard","Map of the Snow Leopard trek from Shana to Gasa, part of the Wanderlust journey","The Snow Leopard trek route, which forms part of this journey."),
 "jomolhari-trek": ("map-jomolhari","Map of the Jomolhari trek route","The Jomolhari trek route."),
 "hidden-trails-of-himalayas": ("map-hidden-trails","Map of the Hidden Trails of Himalayas route across Bhutan","The route across Bhutan."),
}
GROUPS = [("culture","Cultural tours"),("trek","Trekking tours"),("special","Special interest tours")]
# Prices in US dollars per person: (group size, adult, child under 12). Use None if there is no child price.
# A tour that is not listed here shows "On request". To add one, copy a block, change the web address and the numbers, then rebuild.
PRICES = {
 "6-day-happiness-tour": [("1 traveller",4150,3150),("2 travellers",3750,2750),("3 or more",3150,2150)],
}
STATS = { # highest point, distance a day, walking a day
 "druk-path-trek":("4,110 m, Simkota Lake","11 km","5 hours"),"dagala-thousand-lakes-trek":("4,500 m, Dala Tsho","12 km","6 hours"),"nub-tshonapata-trek":("4,350 m, Gochhi La","16 km","6 hours"),
 "jomolhari-trek":("4,850 m, Shinchen La","17 km","7 hours"),"snow-leopard-trek":("5,010 m, Shinchen La","15 km","6 hours"),"snowman-trek":("5,450 m, Gophu La","17 km","7 hours"),"trans-bhutan-trail":("4,200 m","","")}
INTRO7 = "This tour gives you a taste of Bhutan. You will visit the picturesque traditional town of Paro and the vibrant capital city of Thimphu as well as the ancient capital of Punakha. You will explore magnificent Buddhist temples and iconic sites, stroll through the bustling traditional markets, and hike to the iconic Taktsang monastery situated precariously on the side of a cliff face."
