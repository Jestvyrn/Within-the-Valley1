# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define Jermaine = Character('Jermaine', color="#748500")
define George = Character('George', color="#748500")
define Sas = Character('Sas', color="#0e008b" )
define Aisling = Character('Aisling', color="#0e008b" )
define Franky = Character('Franky', color="#0e008b")
define Lucky = Character('Lucky', color="#0e008b")
define Lilian = Character('Lilian', color="#0e008b")
define Jack = Character('Jack', color="#0e008b")
define Daniel = Character('Daniel', color="#0e008b")
define Retsam = Character('Retsam', color="#748500")
define Amber = Character('Amber', color="748500")
define Sloane = Character('Sloane', color="748500")

# The game starts here.

label start:
    "???" "Government Incentives?"
    "???" "Ghost towns... "
    "???" "This will be fun, Ahahaha..."
    "Within the rural countryside of Canada lays a town within a valley."
    "Voldenberg"
    "Voldenberg is labelled as a ghost town. Large infrastructure belonging to inhabitants around 30 years ago."
    "The Canadian Government has deemed larger cities too populated to sustain its people, and has given incentives in money and other goods to anyone willing to move to ghost towns."
    "You are one of those people."
    scene day town hall
    show jermaine labubu
    Jermaine "Hello Newcomers, welcome to Voldenberg. The locals of this town are glad to welcome you into our humble town. It may not be much, but it has sustained us for many generations."
    Sas "(I thought this was a ghost town...)"

    Jermaine "Feel free to explore the town as you please, and make yourself at home."
    hide jermaine labubu
    hide day town hall
    "You look around the room, you remember after that wild trip to the town that you entered the townhall."
    "It's old, the walls slowly chipped by the rain and a lingering musty wood smell from the rotting floorboards. You expected this though."
    scene old house street 1
    "You remember on the bus you took, there was a family of 5, a conspiracy theorist, a florist, a farmer and a priest. It felt odd that they all had a profession and your the only one that's j*bless."
    "As you look around once more, you realize that all the other newcomers have already gone their seperate ways and your left alone."
    "All of a sudden, you spot 2 distant figures arriving your way. One towers over the rest, the other figure being slightly shorter. As they join closer, you notice a smaller townsperson."
    show sage 
    George "You're the freaks they sent over to this town?" 
    hide sage
    show nobara
    Amber "Georgie-boo! You can't say that to our guests! Sorry for that. I'm Amber."
    "A small child pokes his head out of curiosity."
    hide nobara 
    show retsamers
    Retsam "H-hello..."
    hide retsamers
    show nobara
   
    Amber "Want to introduce yourself Sammy?"
    hide nobara
    show retsamers
    Retsam "Uh. I'm R-Retsam."
    hide retsamers
    show uwu
   
    Sas "Where are you guys heading?"
    hide uwu
    show nobara
    Amber "We're going to go into the districts. Would you like us to continue the tour?"
    
    menu:
      "Yes please":
         jump choices1_a
      "No thank you, I'll explore the town myself":
         jump choices1_b
      "No thank you, could you please take me to where I'll be living?":
         jump choices1_common

   
    label choices1_a:
    "As you walk through the town your led into the commercial district, filled with lined with shops on both sides"
    "Well..."
    "There really was only 2 running shops, neither of which were open"
    show sage
    George "This is the commerical district."
    hide sage 
    show nobara
    Amber "We dont really have that many shops open right now... or even that many people to be honest..."
    hide nobara
    show sage
    George "But with the arrival of all ya'll newcomers, things outta change."
    hide sage 
    show nobara
    Amber "I hear one of the newcomers is a florist, thats gotta take up one of these empty stores!"
    hide nobara
    show uwu
    Sas "Wow..."
    Sas "Were you guys planning to buy something from over here?"
    hide uwu
    show nobara
    Amber "Oh no dear, we were simply going this route as it's in route to the agricultural district!"
    hide nobara
    show uwu
    Sas "Agricultural district?"
    hide uwu
    show nobara
    Amber "Well, we only really call it that,"
    Amber "To be honest, our agricultural district is nothing more than abandoned, there really is nobody there to take care of it"
    Amber "Our people only go up there since it's near the river, and..."
    hide nobara
    show sage 
    George "50 years ago our town was abandoned by almost all it's citizens, and since then we have had to run up to the river to get water there ever since."
    George "Real shame none of you guys are good enough to be engineers"
    "George cackles against the rough tension. "
    "You have no choice but to awkardly laugh along"
    "..."
    "As you enter the 'argicultural district' you soon realise that they truly wasn't exagerating." 
    "This place... really had been abandoned."
    George "So, what do yall think of the river?"
    hide sage
    show nobara
    Amber "This river is the towns pride and joy!"
    hide nobara
    show sage 
    George "You know our ancestors only settled here because of this river? It truly is one of a kind!"
    hide sage
    "You stare blanky at the river"
    "..."
    "I mean, it's not a bad river, but theres nothing special about it either, it just seems like nothing but another river"
    show retsamers
    Retsam "And we have one final district we wanna show you!"
    hide retsamers
    "The ever eager child grabs your hand and begins running you back through the town"
    "..."
    show retsamer 
    Retsam "And here it is!"
    hide retsamer
    jump choices1_common
    label choices1_b:
    "As you walk yourself through the town you notice a street filled with empty stores."
    "well, from what you can see there are two shops which have items inside, however, both shops happened to be closed."
    "If this is the towns shopping district..."
    "It seems kinda sad."
    "You brush it off and continue walking throughout the town."
    "Eventually you reach the edge of the town and you hear water flowing..."
    "You look up ahead and see a river."
    "Along the river you notice a path with plenty of footprints running along it's side."
    show uwu
    Sas "(This must be where they gather their water)"
    hide uwu
    "You think back to earlier when you noticed the evident lack of funds throughout the town..."
    "How the empty shops were pratically falling apart... the lanterns around the buildings... "
    show uwu
    Sas "(This place was alot different than back in the city)"
    hide uwu
    "You walk back into the town and wander around a bit more..."
    show nobara
    
    Amber "Oh hey! nice to see you again!"
    hide nobara
    show uwu
    Sas "Oh hi."
    hide uwu
    show sage 
    George "So have you been enjoying our town? it's real different then back in the city I bet."
    hide sage 
    show uwu
    Sas "Yeah... it really is"

    Sas "Hey so... do you guys happen to know where I'll be living?"
    hide uwu
    show nobara
    Amber "Why of course, would you like us to take you there?"
    show uwu
    hide nobara
    Sas "Yes please."
    "..."
    jump choices1_common
    label choices1_common:
    "They walk you to the place you'll be staying for .. hopefully not the rest of your life."
    hide uwu
    show nobara
    Amber "So, what do you think?"
    "You stare at the cottage sitting infront of you, compared to the other homes, it's quite obvious that this was more recently built."
    "It's small... not necissarily in a bad way."
    hide nobara
    show uwu
    Sas "It's... quaint."
    hide uwu
    show sage
    George "Yeah, well, our town has quite limited funding"
    George "Ever since those traitors abanded our town 50 years ago, the government cut our funding to almost zero."
    George "You should be grateful your not sleeping with the pigs."
    hide sage
    show nobara
    Amber "Haha... he's just joking..."
    Amber "Well, we'll be off now, make yourself at home! We promise you won't regret moving here!"
    hide nobara
    "As you watch them leave, you stare back at your small cottage."
    "..."
    "In the distance you hear several soft giggles aproaching"
    "As you turn around you see several figures approaching in the distance."
    show lily
    Lilian "Oh hello! Your that girl who arrived in town along with us right?"

    hide lily
    show uwu 
    Sas "Yes hi! My names Sas, you?"
    hide uwu 
    show lily
    Lilian "Nice to meet you Sas! My names Lilian."
    hide lily
    show jacked 
    Jack "And I'm Jack, but everyone calls me Jacked."
    "He laughs at his own joke."
    hide jacked
    show lily
    Lilian "And these are our three daughters, Amaryllis, Lily, and Azalea."
    hide lily
    show uwu
    Sas "Its nice to meet you all!"
    hide uwu
    show lily
    Lilian "Well we'll see you around later!"
    hide lily
    "They turn around and enter the cottage across from yours."
    "You decide to enter in the home and notice the air feels colder than it should be."
    "Luckily, there were some tools for entertainment. A book shelf, filled with books. A desk that came with a rocking chair."
    "You notice a fireplace by the end of the room. Hmmm. Interesting. How come the room still feels cold?"
    "In the next room, there was a small kitchen. With no oven. Connected to the kitchen led to a bathroom. Inside was a petite bathtub, a sink, and a squatting toilet????"
    "The room smelled like parchment and ink, the walls were poorly painted cream white, and you could see a faint color of red under the paint."
    "There were no windows in the room. At all."
    "..."
    "What do you do now?"
    hide old house street 1
    show street night
    menu:
      "Find your room and go to bed early.":
         jump choices2_a
      "Go outside and try to socialize with some of the other newcomers.":
         jump choices2_b

    label choices2_a:
    "You wrap your blanket over you. Finally, this long day can rest."
    "..."
    "..."
    show green 
    Franky "Aughhhhhhhhhhhhhhhhhhhhhhhhhh! Where is it!"
    hide green 
    "You're woken up by a loud groan."
    "Maybe if you zone it out he'll stop."
    "He keeps groaning."
    "Maybe a few more minutes."
    "..."
    "Hes not stopping."
    "You can't sleep in these conditions."
    "You get out of bed, adorn your attire and go out to investigate the sounds."
    show green 
    Franky "Where is it?!?"
    hide green 
    show uwu
    Sas "Dude! People are trying to sleep here!"
    hide uwu 
    show green
    Franky "Sorry! I'm just trying to find a picture."
    hide green 
    "You rub open your eyes to see a man."
    show uwu 
    Sas "What are you trying to find?"
    hide uwu 
    show green
    Franky "A picture of me and my twin sister, Lucky. I'm Franky by the way."
    hide green 
    show uwu
    Sas "Well Franky, I don't think you'll find your picture at night. It's pitch dark and the lanterns aren't enough light to find it."
    hide uwu 
    show green
    "Franky looks down and grimaces. He's like a sad puppy."
    hide green 
    show uwu 
    Sas "How about this. We'll wake up early tommorow and find it when the sun is brightly out. It's not like it'll grow legs and run away, right?"
    hide uwu 
    
    "Franky nods and says good night. I guess it's time to go back to bed."
    jump choices2_common

    label choices2_b:
    "You walk outside to the foyer. The moon rising to the zenith and a humming blue light fills the town."
    "In the calm darkness, you hear panting and crying nearby; booming screams and shouts on the opposite side of the residential buildings."
    show aa
    Aisling "Calm down you bigum! There is no person coming out of the river." 
    hide aa
    show green 
    Franky "You have to believe me!"
    hide green 
    "You see Franky clawing at Aisling. His red eyes tearing up trying to hold onto Aisling for support."
    show aa
    Aisling "Get off me you weirdo!"
    hide aa
    show uwu
    Sas "Whats going on?"
    hide uwu 
    show aa
    Aisling "This freak was yapping to me all about his 'Theory.'" 
    hide aa
    "Franky's face is purple with fear. He's shivering, his eyes red with tears." 
    show green 
    Franky "It... It was."
    hide green 
    "Aisling pushes Franky to the ground."
    "Franky falls to the ground and lets out a squeal."
    show green 
    Franky "Agh!"
    hide green 
    show luckys
    Lucky "Franky!"   
    hide luckys 
    "A woman runs across to Aisling"
    show luckys 
    Lucky "What the hell are you doing?!"
    hide luckys
    show aa
    Aisling "This hoodlum is tryna kill me with his crying."
    hide aa
    show luckys
    Lucky "So you shove him to the ground instead of trying to calm him down?!"
    hide luckys 
    show aa
    Aisling "Lady, if a dog is trying to bite the living crap out of me. I'm going to calm it down rather than give it some treats." 
    hide aa 
    show luckys 
    Lucky "Ugh, let's just go Franky."
    hide luckys 
    "Lucky picks up Franky, her golden hair encompassing Franky. He limps with her."
    show aa 
    Aisling "Tch, freaks."
    hide aa 
    "Aisling walks away, towards the other districts."

    menu:
      "Go and find Franky.":
         jump choices3_a
      "Go and explore other areas.":
         jump choices3_b
   

    label choices3_b:
    "You decide to walk back to your side of the foyer." 
    "Walking back, a faint reflective shine comes from a crack in the floor."
    "You look down and find a small picture taken of Franky and Lucky. They seem to look younger than you remember presently."
    "You recieve a picture of Franky." 
    "You pocket it and keep walking."    
    "..."
    "After wandering for a bit you decide to go back home and go to sleep."
    jump choices2_common
    label choices3_a:
    "You decide to go find Franky."
    "What did he mean by person in the river?"
    "You follow the streak of tears towards a room with no lights on."
    "You knock on the door, the lights sprawl on."
    "The door slowly creaks open."
    show green 
    Franky "Hello?"
    hide green 
    "He sniffles, the dried cracks on the creases of his eyes reflect the golden hues of the room."
    show green 

    Franky "Do you need something?"
    hide green 
    menu: 
      "Whose the person in the river?":
         jump choices4_a
      "Are you okay?":
         jump choices4_b

    label choices4_a:
    show green 
    Franky "Oh.."
    hide green 
    "He opens the door, gesturing to come in."
    "You see all the posters within the room."
    "Many articles of missing persons, weird phenomena and... wendigo??"
    "Franky lies down on his bed. He stares up to meet your eyes."
    show green 
    Franky "I saw a person come out of the river."
    Franky "They kept growing and growing out of the river. It's had no eyes, it had no features. Yet I felt it's gaze. It looked at me and I couldn't move."
    hide green 
    show uwu 
    Sas "..."

    hide uwu 
    show green
    Franky "You believe me right?"
    Sas "..."
    hide uwu 
    show green
    "Franky stares at you. He's like a little puppy."
    Sas "Yes...."
    hide uwu 
    show green
    hide green 
    "You agree with little to no sincerity."
    show green 
    Franky "Thank you."
    hide green 
    jump choices4_common

    label choices4_b:
    show green 
    Franky "..."
    hide green 
    "Franky opens the door, gesturing for you to come in."
    "Franky lies down on his bed. His eyes look up to meet yours."
    show green 

    Franky "I'm okay, I'm glad someone tries to understand me."
    hide green 
    show uwu
    Sas "I just thought it wasn't fair of him to shove you."
    hide uwu 
    show green
    Franky "It's my fault anyways, I was just so afraid. I was afraid I would see things again and no one would believe me. I would be the psycho one more time."
    hide uwu 
    show green
    Sas "Don't say that about yourself, he was just a jerk."
    hide uwu 
    show green 
    Franky "Thank you."
    hide green 
    jump choices4_common

    label choices4_common:
    "..."
    "You wait around for the bit. You don't know what else to ask him. It's clear he's going through something right now."
    "..."
    "Franky gasps."
    show green 
    Franky "I lost my picture!"
    "Franky looks around the room. His eyes darting around for a picture."
    hide green 
    show uwu 
    Sas "What's going on?"
    hide uwu 
    show green
    Franky "I lost my picture of me and Lucky! I can't loose it. I need it back!"
    "He shoots up towards the door."
    Sas "Calm down, it's night, I don't think you'll be able to find it right now."
    hide uwu 
    
    "Franky gives a small grimace. His eyes die down. He's lost it."
    show uwu 

    Sas "How about this, we'll go together at the crack of dawn to find it. It's not like it'll loose."
    hide uwu 
    "Franky looks up, he nods and says goodnight to you."
    "It's late as well, you should also go to bed." 
    "..."
    label choices2_common:
    "You snuggle back into bed, wrapping it over your entire body."
    "You're like a warm toasty burrito with all your favourite toppings."
    "Just thinking about it makes you drool."
    "You're eyes slowly shut as the light fades in your room."
    "Just before your vision is gone, you see a figure walking across towards Franky's room." 

    "...."
    "It's morning."
    "You expect to hear a rooster."
    "???" "CAW CAW!!!!"
    "There it is."
    "???" "CAW CAAAAAAAAAAAAAAAAAAAAAAH!!!!"
    "It's starting to sound more like screaming."
    "???" "AAAAAAAAAAAAAHHHHHHHH!!!!"
    "That's screaming."
    "Again, your sleep is broken by someone who has no manners for other peoples sleep."
    "You rub your eyes, splash some water on your face and adorn your favourite attire."
    "You go outside and exit, to investigate the commotion." 
    "It's such an amazing morning, the birds are chirping and sun is shining."
    "It smells like someone is cooking bacon, maybe that's why they're screaming. You would too if you know they made bacon for you in the morning."
    "It also smells... like iron."
    show luckys 
    Lucky "You monster!"
    hide luckys 
    show aa 
    Aisling "Calm down lady!"
    hide aa 
    show luckys 
    Lucky "You killed him! You said you would put him down!"
    hide lucky 
    show aa 
    Aisling "I was just joking! I didn't mean any harm with it."
    hide aa 
    "That's when you spot it."
    "It wasn't bacon."
    "You look up towards IT."
    "The towns people are gathered at Franky's door." 
    "Franky is nailed to it. His hands and legs are pinned with the blood ridden nails. A message is burnt onto his skin."
    "You let go of the moment, yet you could not let go of your heart. Now you carry the weight of something no longer yours. A sacrifice is needed to enter the future."
    show aa
    Aisling "Why would I want to kill him!?"
    hide aa
    show luckys 
   
    Lucky "Because your a jerk who couldn't understand that he was afraid last night. It's the same reason you shoved him to the ground last night!"
    hide luckys 
    "The tension is able to be cut with your palm."
    "Everyone is silent, no one dares to speak."
    show jacked 
    Jack "Let's all calm down, we don't need to antagonize anyone currently."
    hide jacked 
    show sloany
    
    Sloane "You fool, obviously someone here murdered this poor man. Who would come all the way to the countryside, do all this hard work and leave back to whatever hell they come from. It's certainly not reasonable."
    hide sloany 
    show lily 
    Lilian "But we don't need to yell at each other when tensions are high. We just need to take a deep breath."
    hide lily 
    show sloany 
    Sloane "We need to get the murderer out of our town immediately. All the signs point to him!"
    hide sloany
    "She points her painted finger at Aisling"
    show sloany 
    Sloane "Tensions were high, obviously this big oaf was mad at their argument yesterday. He decided to kill him with his tools from his profession. It's all cut and dry."
    hide sloany
    show sage 
    George "Aisling had a smoke with me at night. I would've known if he'd done anything."
    hide sage 
    show priest 

    Daniel "I saw that woman out talking with the poor boy at night."
    hide priest 
    "The priest points to you."
    show priest
    Daniel "I was out trying to find water at the river, when I came back I found her talking with him. Although it's not clear what she was trying to do."
    hide priest 
    show uwu 
    Sas "I was going to help him try and find his missing photo."
    hide uwu 
    show sloany 
    Sloane "So it was you! You had the photo."
    hide sloany 
    "You feel their gaze eye you up and down."
    "How will you defend yourself?"
    


    return















    

    



