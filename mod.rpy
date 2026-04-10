define s = Character("Sayori")
define y = Character("Yuri")
define n = Character("Natsuki")
define m = Character("Monika")
define mc = Character("[player]")
define u = Character("???")

default poems2_shared = 0
default sayori2_done = False
default natsuki2_done = False
default yuri2_done = False
default monika2_done = False

label mod:
    scene bg residential_day with wipeleft_scene
    pause(0.1)
    play music t2
    "As usual, I was walking to school, completely unaware that anything could possibly go wrong."
    "Suddenly, I heard the sound of a siren behind me."
    "I would be worried if this were the first time, but it's just Sayori running toward me, waving her arms."
    "Why is she even after me this time?"
    u '"HEEEEEEY!"'
    "Sayori ran toward me at roughly three Sayoris per second."
    show sayori 1p at t11 zorder 1
    with dissolve
    s '"Phew... I finally caught you this time!"'
    "And here I was hoping that wouldn't happen."
    show sayori 2a at t11
    with dissolve
    s '"Thanks for waiting for me, that’s really sweet of you."'
    mc '"Yeah, no problem."'
    "Dear lord... why me?"
    "And here I was hoping to have a normal day."
    show sayori 4a  zorder 1
    with dissolve
    s "\"By the way, today you're coming with me to my club.\""
    show sayori 4a zorder 2
    with dissolve
    mc "\"But I don't want to join any club.\""
    "I was perfectly fine with the life I already had."
    "My grades are pretty bad, people at school love making fun of me, and Sayori is basically my only friend."
    "{i}Sayori...{/i}"
    "Although... maybe I'm not completely satisfied with everything."
    "But Sayori forbids me from thinking about that for too long."
    "She says my IQ is too low for thoughts like that."
    "Which isn't entirely true."
    "Recently we had an IQ test at school."
    "My score was 67."
    "I didn't know if that was a lot or a little, so I asked my mom."
    "She said I did a great job and that it was a very big number."
    "Just to be sure, she asked me to count up to it."
    "And you know what?"
    "67 really is a VERY big number."
    "I even had to use a calculator so I wouldn’t lose count."
    "After that, I was completely convinced that I'm actually pretty smart."
    show sayori 1q at t11 zorder 2
    with dissolve
    s '"Oh please, like anyone cares about your opinion."'
    show sayori 4a at t11
    s "\"Either you come with me, or I'll lock you in the girls’ bathroom again.\""
    s '"Just like last time."'
    show sayori 4r at t11 zorder 3
    with dissolve
    mc '"NO, not that again!"'
    mc "\"Fine, Sayori... I'll go to your club.\""
    "Last time Sayori locked me in a bathroom, things ended very badly."
    "They made me give a presentation."
    "The topic was:"
    "{i}'Why you shouldn't spy on girls in the bathroom.'{/i}"
    "Even though I was literally just trying to escape."
    "On top of that, I had to clean the school bathrooms for a whole week."
    "Now I have a nickname."
    "'Commander of the Bathrooms.'"
    "Mom said it's a great nickname."
    "Because commander is an important position."
    "I hope someday I'll be promoted to general."
    "Then Mom will definitely be proud of me."
    "As for Sayori..."
    "She jokes like this all the time."
    "But I don't really have any other friends."
    "So I keep hanging out with her anyway."
    "For example, last week she locked me in a classroom."
    "And I stayed there the entire weekend."
    "On Monday she said she did it so I wouldn't be late for school."
    "..."
    "I guess that makes sense."
    "Man... what a caring friend I have."
    "I hope she keeps taking care of me like that."
    show sayori 4r at t11 zorder 2
    with dissolve
    s "\"Great! I'll come get you after classes.\""
    mc '"Alright."'
    scene bg class_day with wipeleft_scene
    "Classes went as usual."
    "Except for the fact that I barely made it to school carrying my backpack."
    "It feels like it weighs a ton."
    "But that wasn't even the worst part."
    "This morning I tripped over my own shoelaces, then realized I forgot my math homework at home."
    "And the teacher hit me with his classic line: 'Did you forget your head at home too?'"
    "I panicked for a second, but then I checked and my head was still there."
    "Good thing I didn't forget it {i}this time{/i}."
    "On top of that, during lunch I somehow managed to spill soup all over myself."
    "{i}Three times...{/i}"
    "But the most important thing is that I survived."
    "Now I just needed a plan for surviving tomorrow."
    "Suddenly, a loud crash echoed through the room and the door flew off its hinges."
    "Oh. Nothing unusual. That's just Sayori entering the classroom."
    show sayori 1a at t11 zorder 2
    "Sayori walked up to me."
    s '"So, ready for some humiliation? I mean— the club."'
    "Sayori probably just misspoke. I'm sure I shouldn't worry about that."
    mc "\"Yeah… but I'm still a little nervous.\""
    s "\"Don't worry, we won't humiliate you too much.\""
    show sayori 5b zorder 2
    s' "{i}At least not today.{/i}"'
    "Sayori mumbled that last part under her breath, so I didn't hear it."
    mc "\"Alright, let's go.\""
    show sayori 2q zorder 2
    s '"Great! The fun is about to begin."'
    "Well, if it's actually fun, maybe it won't be that bad."
    "Besides, Sayori promised she'd tease me less."
    "Maybe she'll even stop hitting me."
    "That would be nice."
    "But before I could finish that thought, Sayori grabbed me by the ear and dragged me toward the door, bumping into every desk along the way."
    "It hurt a little, but Sayori said she was performing a 'crash test' on my body, which is apparently very beneficial for me."
    "Man, Sayori is so caring. I really hope she keeps taking care of me like this."
    scene bg corridor with wipeleft_scene 
    stop music fadeout 2.0
    "And here I am… in a place I was literally dragged into by force. The Literature Club. Sounds harmless… what could possibly go wrong?"
    "I'm still nervous, but hopefully Sayori will support me."
    "We walked into the room."
    play sound closet_open
    scene bg club_day with wipeleft_scene
    pause(0.1)
    play music t3
    show sayori 1a at l42 zorder 2 
    s '"Everyone! I brought a new member!"'
    mc '"I… technically walked here myself… I think…"'
    show natsuki 1b at t43 zorder 2
    with dissolve
    u "\"What?! That's the new guy?\""
    show natsuki 4b zorder 2 at f43
    u '"He looks like he got lost on his way to the cafeteria."'
    mc "\"Hey! I don't—\""
    "I paused for a second."
    mc '"…okay, that happened once."'
    "Sayori leaned toward me and whispered."
    show sayori 2a zorder 2 at f42 
    show natsuki 4b zorder 1 at t43 
    s "\"That's Natsuki. Just ignore her when she acts like that.\""
    show sayori 2a zorder 1 at t42  
    show yuri 1a at t44 zorder 1 
    with dissolve
    u '"H-he looks… um… rather… suitable for literary development."'
    show sayori 2c zorder 2 at f42
    show yuri 1a zorder 1 at t44   
    s "\"Yuri, did you mean 'easy prey'?\""
    show sayori 2c zorder 1 at t42
    show yuri 3p zorder 2 at f44
    y '"I-I never said that! Although…"' 
    show yuri 4b zorder 2 
    y '"perhaps he really does… ahem… need some help."'
    show yuri 4b zorder 1 at t44
    show natsuki 4w zorder 2 at f43
    n '"Help? He probably needs instructions on how to breathe."'
    mc '"I know how to breathe!"'
    n '"Prove it."'
    "{i}Deep breath...{/i}"
    show natsuki 4w zorder 1 at t43
    show sayori 2x zorder 2 at f42
    s "\"Wow, he did it! I'm proud of you!\""
    show sayori 2x at t41 zorder 1
    show monika 1a at t42 zorder 2
    with dissolve
    m '"Oh, have you all met already?"'
    show monika 2b zorder 1 at f42
    m  "\"Welcome to the Literature Club! I hope you'll find some… inspiration here.\""
    mc "\"Thanks… hopefully I'll at least survive.\""
    "I already knew Monika. We were in the same class."
    "Hopefully she won't judge every single thing I do."
    show sayori 4a zorder 2  at f41
    show monika 2b zorder 1 at t42
    s "\"Don't worry! If anything breaks—we'll fix you!\""
    show sayori 4a zorder 1 at t41
    show natsuki 1b zorder 2 at f43
    n '"Or break you completely."'
    show natsuki 1b zorder 1 at t43
    show yuri 2f zorder 2 at f44
    y '"That… is also a form of development…"' 
    mc "\"I'm starting to regret not staying home…\""
    show yuri 2f zorder 1 at t44
    show sayori 4a zorder 2 at f41
    s "\"Too late! You're officially ours now!\""
    show sayori 4a zorder 1 at t41
    show monika 2b zorder 2 at f42
    m "\"Then let's begin the club meeting.\""
    show monika 1k zorder 2 
    m '"And please try not to break the new member on his first day."' 
    show monika 2k zorder 1 at t42
    show natsuki 1w zorder 2 at f43
    n '"No promises."' 
    "Great. I'm surrounded by four girls, and each of them is dangerous in her own way. Looks like my normal life is officially over."
    show natsuki 1w zorder 1 at t43
    show monika 1a zorder 2 at f42
    m "\"Since that's settled, let's celebrate our new member with cupcakes and tea.\""
    scene bg club_day with dissolve
    "The girls push the desks together to form one big table."
    "They sit me down with them. There's tea in front of me. I'm not sure how to drink it without being judged..."
    show sayori 1c at t21 
    with dissolve
    s "\"Well, it's tea. You don't have to be afraid of it!\""
    mc "\"I'm just not sure... are there rules or something?\""
    show natsuki 4b at t22
    with dissolve
    n "\"Yeah. Don't spill it on yourself like you did with that soup in the cafeteria.\""
    mc '"HEY! How do you know about that?!"'
    show sayori 2a zorder 2 at f21
    show natsuki 4b zorder 1
    s '"I keep a diary of his embarrassing moments."'
    mc '"WHAT?"'
    "Suddenly, Natsuki places a plate covered in foil on the table."
    show sayori 2a zorder 1 at t21
    show natsuki 1g zorder 2 at f22
    n '"Alright, forget the tea. Eat this instead. I made it."'
    "I pick up a cupcake and examine it carefully."
    mc '"It looks... way too good for me."'
    show natsuki 4f zorder 2
    n "\"If you say you're afraid to eat it, I'm kicking you out.\""
    mc "\"No, no! I'm just... mentally preparing myself.\""
    "I take a bite of the cupcake."
    "Whoa. That's... actually really good."
    mc '"Wow... this is really good."'
    show natsuki 1s zorder 2
    n '"Well... obviously."'
    show natsuki 1s zorder 1 at t22
    show sayori 4x zorder 2 at f21
    s "\"WHOA! He didn't mess it up!\""
    mc '"Why do I get the feeling you were expecting the opposite?.."'
    show sayori 4x at t31 zorder 1
    show natsuki 1s at t32 zorder 1
    show yuri 1b at t33 zorder 2
    with dissolve
    y "\"Um... now that you're here...\""
    show yuri 1b at f33 zorder 2
    y '"C-could I ask... what kind of books you like to read?.. "'
    "Great question... too bad I don't have a great answer."
    mc '"Well... I... read... sometimes..."'
    show yuri 1b zorder 1 at t33
    show natsuki 1e zorder 2 at f32
    n "\"That's not an answer.\""
    show natsuki 1e zorder 1 at t32
    show sayori 1a zorder 2 at f31
    s "\"He reads the cafeteria menu! Sometimes he even gets it right!\""
    mc '"HEY!"'
    show sayori 1a zorder 1 at t31
    show yuri 1c zorder 2 at f33
    y "\"T-that's... still a start...\""
    show sayori 1a at t41 zorder 1
    show natsuki 1a at t43 zorder 1
    show yuri 1c at t44 zorder 1
    show monika 1a at t42 zorder 2
    with dissolve
    m "\"Don't worry, everyone finds their own path in literature.\""
    mc '"Thanks... I think..."'
    show monika 1a zorder 1
    show yuri 2m zorder 2 at f44
    y '"F-for example, I like... deeper, more atmospheric books..."'
    show yuri 4b zorder 2
    y '"Complex plots... psychological themes..."'
    show sayori 2x zorder 2 at f41
    show yuri 4b zorder 1 at t44
    s '"In other words, books where you understand nothing for the first 50 pages!"'
    show sayori 2x zorder 1 at t41
    show yuri 3p zorder 2 at f44
    y '"S-Sayori!"'
    show yuri 3p zorder 1  at t44
    show natsuki 1m zorder 2 at f43
    n '"Yeah, and then another 50 pages wondering why you even started."'
    show yuri 4b zorder 2 at f44
    show natsuki 1m zorder 1 at t43
    y "\"That's... not entirely accurate...\""
    show yuri 2f zorder 2
    y '"A-and you... maybe... would like to try something like that?.. "'
    mc '"If it has... pictures..."'
    show yuri 2f zorder 1 at t44
    show natsuki 5w zorder 2 at f43
    n '"Oh my god."'
    show natsuki 5w zorder 1 at t43
    show sayori 1x zorder 2 at f41
    s "\"Don't worry! We'll find him a picture book!\""
    show sayori 1x zorder 1 at t41
    show monika 1k zorder 2 at f42
    m "\"I'm sure we have something for every level.\""
    "Great. I've officially been categorized as 'beginner level with pictures'."
    scene bg club_day with wipeleft_scene
    "I'm starting to relax a little... maybe this isn't so bad..."
    "But suddenly Monika claps her hands lightly to get everyone's attention."
    show monika 1a at t11 zorder 2
    with dissolve
    m "\"Alright, everyone! Now that we've met...\""
    "\"Oh no. Whenever she says that, it never ends well...\""
    show monika 2b
    m "\"I have a great idea to help our new member get comfortable!\""
    show sayori 1x at f21 zorder 2
    with dissolve
    show monika 2b at t22 zorder 1
    s "\"Ooooh, this is gonna be fun!\""
    "\"Sayori looks at me with a devilish smile.\""
    mc "\"Why do I already not like this?..\""
    show sayori 1x at t31 zorder 1
    show monika 2b at t32 zorder 1
    show natsuki 5w at f33 zorder 2
    n "\"Because it's definitely something stupid.\""
    show monika 2a zorder 2 at f32
    show natsuki 5w zorder 1 at t33
    m "\"Let's all write a poem for tomorrow!\""
    mc "\"...\""
    mc "\"Wait. What?\""
    show sayori 4r at h31
    show monika 2a zorder 1 at t32
    s "\"POEMS!\""
    mc "\"I don't know how to write poems.\""
    show sayori 4r zorder 1
    show natsuki 5e zorder 2 at f33
    n "\"That much is obvious.\""
    show sayori 4r at t41 zorder 1
    show monika 2a at t42 zorder 1
    show natsuki 5e at t43 zorder 1
    show yuri 1j at f44 zorder 2
    y "\"T-that's okay... it... comes with practice...\""
    mc "\"Is there an option... not to practice?\""
    show yuri 1j at t44 zorder 1
    show sayori 4x at f41 zorder 2
    s "\"Nope~\""
    show sayori 4x at t41 zorder 1
    show monika 2k at f42 zorder 2
    m "\"Don't worry, it's just a way to express yourself.\""
    mc "\"What if I have nothing to express?.. \""
    show monika 2k zorder 1 at t42
    show natsuki 1e zorder 2 at f43
    n "\"Then express the emptiness. That'll suit you.\""
    show natsuki 1e zorder 1 at t43
    show sayori 1h at f41 zorder 2
    s "\"Oh! He can write a poem about trying to drink tea!\""
    mc "\"That was a complicated situation!\""
    show sayori 1h at t41 zorder 1
    show yuri 2d at f44 zorder 2
    y "\"T-that... could actually be... quite symbolic...\""
    mc "\"Are you all serious right now?..\""
    show yuri 2d at t44 zorder 1
    show monika 1a zorder 2 at f42
    m "\"Absolutely.\""
    show monika 5a zorder 2
    m "\"Tomorrow we'll all share our poems.\""
    "And that's that. My fate is sealed. I'm going to be forced to write poetry... and probably judged for it."
    "It can't possibly get worse."
    "Sayori leans toward me and whispers."
    show monika 5a zorder 1 at t42
    show sayori 2x at f41 zorder 2
    s "\"{i}Don't worry... if anything, I'll help!{/i}\""
    mc "\"For some reason that scares me even more...\""
    show sayori 2x at t41 zorder 1
    show natsuki 1w zorder 2 at f43
    n "\"It should.\""
    show natsuki 1e zorder 1 at t43
    show yuri 4a at f44 zorder 2
    y "\"I... could also... give you advice... if you want...\""
    mc "\"Thanks... I think I'll need all the help I can get...\""
    show yuri 4a at t44 zorder 1
    show monika 2b zorder 2 at f42
    m "\"Then it's settled!\""
    m "\"Everyone writes a poem for tomorrow~\""
    scene bg club_day with wipeleft_scene
    "Great. I came here to drink tea... and I'm leaving with homework. Worst deal of my life."
    "But hopefully Sayori will at least keep her promise about not bullying me."
    "Either way... I guess I should work on that poem."
    "Hopefully I can come up with something... and they won't yell at me too much."
    stop music fadeout 2.0
    scene black with fade
    "The next day..."
    scene bg class_day with fade
    pause(0.1)
    play music t2
    "..."
    "This will be my second day in the literature club."
    "Yesterday they told me to write a poem."
    "I tried."
    "I really tried."
    "...for about three minutes."
    "After that I realized poetry is not my thing."
    "So I came up with a genius plan."
    "I wrote 20 random words for each girl."
    "That's basically a poem... probably."
    scene bg corridor with wipeleft_scene
    "Hopefully today will be a better day than yesterday."
    "Although... the girls seemed to like me."
    "Especially Natsuki."
    "I think she liked me the most."
    "She'll probably be happy to see me today."
    "I walk into the room."
    stop music
    play sound closet_open
    scene bg club_day with wipeleft_scene
    pause(0.1)
    play music t3
    "\"I ended up arriving last. Everyone else was already here.\""
    "\"When the door opened, Sayori immediately walked over to me.\""
    show sayori 1a at t11 zorder 2
    with dissolve
    s "\"Oh! You made it!\""
    show sayori 1a at t21 zorder 1
    show monika 1a at t22 zorder 2
    m "\"Welcome back!\""
    show sayori 1a at t31 zorder 1
    show monika 1a at t32 zorder 1
    show yuri 1b at t33 zorder 2
    y "\"W-we're… really curious to see… your poem…\""
    show sayori 1a at t41 zorder 1
    show monika 1a at t42 zorder 1
    show yuri 1b at t44 zorder 1
    show natsuki 1b at t43 zorder 2
    n "\"Wait.\""
    "\"Natsuki looks at me suspiciously.\""
    show natsuki 2g zorder 2 at f43
    n "\"I have a bad feeling about this.\""
    show natsuki 2g zorder 1 at t43
    show sayori 2x zorder 2 at f41
    s "\"And I have a good feeling! That always means it's going to be funny!\""
    show sayori 2x zorder 1 at t41
    show natsuki 5w zorder 2 at f43
    n "\"Monika.\""
    show natsuki 5w zorder 1 at t43
    show monika 1b zorder 2 at f42
    m "\"Yes?\""
    show natsuki 5w zorder 2 at f43
    show monika 1b zorder 1 at t42
    n "\"Let's share poems now instead of waiting until the end.\""
    show natsuki 5w zorder 1 at t43
    show monika 1d zorder 2 at f42
    m "\"Hm? Why?\""
    show natsuki 1e zorder 2 at f43
    show monika 1d zorder 1 at t42
    n "\"Because if he reads his poem last…\""
    show natsuki 5e zorder 2
    n "\"we might be stuck here until night.\""
    mc "\"Hey!\""
    show natsuki 5e zorder 1 at t43
    show yuri 1i zorder 2 at f44
    y "\"T-that… might actually take… some time…\""
    mc "\"Why are you all so sure it'll be bad?!\""
    show natsuki 4n zorder 2 at f43
    show yuri 1i zorder 1 at t44
    n "\"Because I'm looking at you.\""
    show natsuki 4n zorder 1 at t43
    show monika 1l zorder 2 at f42
    m "\"Well… since everyone seems so curious…\""
    show monika 1j zorder 2
    m "\"Let's start right now.\""
    show monika 1j zorder 1 at t42
    show sayori 2j zorder 2 at f41
    s "\"You *did* write a poem… right?\""
    mc "\"Of course.\""
    s "\"Why did you say that like you're lying?\""
    mc "\"I'm not lying!\""
    "Technically… I'm not lying."
    "It's just… not exactly a poem."
    show sayori 2j zorder 1 at t41
    show natsuki 4i zorder 2 at f43
    n "\"Alright, show it already.\""
    mc "\"Okay… just don't judge too harshly.\""
    n "\"I'm already scared.\""
    show natsuki 4i zorder 1 at t43
    show yuri 2i zorder 2 at f44
    y "\"I… might be a little scared too…\""
    show yuri 2i zorder 1 at t44
    show sayori 4r zorder 2 at f41
    s "\"I'm ready to laugh!\""
    show sayori 4r zorder 1 at t41
    show monika 2b zorder 2 at f42
    m "\"Then let's begin~\""
    scene bg club_day with wipeleft_scene
    "Great."
    "Now they're about to witness… the poetry of the next generation."
    "…a list of 20 random words."
    stop music
    scene bg club_day with wipeleft_scene
    pause(0.1)
    play music t5
label poem_sharing:

    $ sayori_done = False
    $ natsuki_done = False
    $ yuri_done = False
    $ monika_done = False
    $ poems_shared = 0

    jump poem_menu

label poem_menu:

    if poems_shared == 0:
        "So… who will be the first to read my disaster?"

    elif poems_shared == 1:
        "I wonder who will suffer next..."

    elif poems_shared == 2:
        "Will they yell at me this time?"

    elif poems_shared == 3:
        "Just one more round to survive..."

    menu:

        "Sayori" if not sayori_done:
            $ sayori_done = True
            $ poems_shared += 1
            jump poem_sayori

        "Natsuki" if not natsuki_done:
            $ natsuki_done = True
            $ poems_shared += 1
            jump poem_natsuki

        "Yuri" if not yuri_done:
            $ yuri_done = True
            $ poems_shared += 1
            jump poem_yuri

        "Monika" if not monika_done:
            $ monika_done = True
            $ poems_shared += 1
            jump poem_monika


label poem_sayori:
    show sayori 1x at t11 zorder 2
    with dissolve
    s "\"Oh! Let me see!\""
    s "\"Sun...\""
    s "\"Joy...\""
    show sayori 2n zorder 2
    s "\"...depression?\""
    mc "\"...\""
    show sayori 2s zorder 2
    s "\"WOW!\""
    mc "\"Why 'wow'?\""
    show sayori 4s zorder 2
    s "\"This is the best thing you've ever written in your life!\""
    mc "\"This is literally the first poem of my life.\""
    show sayori 2x zorder 2
    s "\"Then you started with a masterpiece!\""
    s "\"I especially like 'sun' and 'joy'!\""
    show sayori 4q zorder 2
    s "\"They feel so warm!\""
    show sayori 2x zorder 2
    s "\"And 'depression'...\""
    mc "\"That one was accidental.\""
    s "\"It's a very deep metaphor!\""
    s "\"Sometimes life is sunshine...\""
    s "\"sometimes joy...\""
    show sayori 1y zorder 2
    s "\"and sometimes you just lie in bed and don't want to get up.\""
    mc "\"That sounds a little too real.\""
    show sayori 2a zorder 2
    s "\"Okay! Now my poem!\""
    call showpoem(poem_s1)
    show sayori 2x zorder 2
    s "\"Well? Isn't it cute?\""
    mc "\"Yeah… it's very… energetic.\""
    s "\"I tried my best!\""
    s "\"But your poem is still my favorite.\""
    mc "\"It's literally just a list of words.\""
    show sayori 1d zorder 2
    s "\"It's a creative list of words!\""
    mc "\"I'm glad at least you liked it.\""
    show sayori 2c zorder 2
    s "\"Of course I did!\""
    show sayori 1q zorder 2
    s "\"Honestly… I'm just happy you wrote anything at all.\""
    mc "\"Those are some very low expectations.\""
    show sayori 1x zorder 2
    s "\"Well… it's you.\""
    mc "\"Thanks for the support.\""
    s "\"Alright! Go show it to the others!\""
    s "\"I want to see their faces!\""
    hide sayori
    with dissolve
    jump poem_after

label poem_natsuki:
    show natsuki 1m at t11 zorder 2
    with dissolve
    n "\"Hmph... Alright, hand it over.\""
    show natsuki 1s zorder 2
    n "\"Hmm...\""
    n "\"Cupcake...\""
    n "\"Cute...\""
    show natsuki 1v at hop
    n "\"...dad.\""
    mc "\"I feel like yelling is about to happen.\""
    n "\"WHAT IS THIS?\""
    mc "\"Poetry.\""
    show natsuki 5p zorder 2
    n "\"This isn't poetry, this is a psychopath's grocery list.\""
    mc "\"But it has your words!\""
    show natsuki 1q zorder 2
    n "\"Yeah, 'cupcake' and 'cute' are normal!\""
    show natsuki 1o zorder 2
    n "\"But why the heck did you write 'dad' in a poem about cupcakes?!\""
    mc "\"I was writing random words!\""
    show natsuki 5n zorder 2
    n "\"I can see that!\""
    show natsuki 2r zorder 2
    n "\"Cupcake and cute make sense!\""
    n "\"But where did 'dad' even come from?!\""
    mc "\"I panicked.\""
    show natsuki 1v zorder 2
    n "\"You panicked… and the first word you wrote was 'dad'?\""
    mc "\"Now that you say it like that, it does sound weird.\""
    show natsuki 3s zorder 2
    n "\"Whatever...\""
    n "\"At least you spelled cupcake right.\""
    mc "\"That was the easiest part of my creative process.\""
    show natsuki 1c zorder 2
    n "\"Fine. Here's my poem.\""
    call showpoem(poem_n1)
    show natsuki 1e zorder 2
    n "\"Well?\""
    mc "\"It's cute.\""
    show natsuki 4f zorder 2
    n "\"What did you just say?\""
    mc "\"It's much better than mine.\""
    show natsuki 5w zorder 2
    n "\"That's not hard.\""
    mc "\"Hey.\""
    show natsuki 2h zorder 2
    n "\"I still don't understand how you wrote 'cupcake', 'cute'... and 'dad' in the same poem.\""
    mc "\"Creative crisis.\""
    show natsuki 5i zorder 2
    n "\"Brain crisis.\""
    mc "\"That's rude.\""
    show natsuki 5z zorder 2
    n "\"But honest.\""
    show natsuki 1a zorder 2
    n "\"Alright… go show it to the others.\""
    mc "\"Why do I feel like you want to watch them suffer?\""
    n "\"Because I do.\""
    hide natsuki
    with dissolve
    jump poem_after

label poem_yuri:
    show yuri 4a at t11 zorder 2
    with dissolve
    y "\"C-Can I take a look…?\""
    mc "\"Sure.\""
    "I handed Yuri my poem."
    show yuri 2g zorder 2
    y "\"Darkness…\""
    y "\"Abyss…\""
    show yuri 3y6 zorder 2 
    y "\"…suicide…\""
    mc "\"...\""
    mc "\"I swear I didn’t mean to!\""
    y "\"Those are… very strong words…\""
    y "\"'Darkness' and 'abyss' create… a very deep atmosphere…\""
    show yuri 3y4 zorder 2
    $ style.say_dialogue = style.edited
    y '{i}"And… “suicide”…"{/i}'
    $ style.say_dialogue = style.normal
    show yuri 3y5 zorder 2
    mc "\"I was honestly just picking random words.\""
    show yuri 2m zorder 2
    y "\"Sometimes… randomness reveals… a person’s hidden thoughts.\""
    mc "\"That sounds a little scary.\""
    show yuri 3p zorder 2
    y "\"S-sorry! I didn’t mean it like that!\""
    show yuri 4c zorder 2
    y "\"Here… you can read my poem now.\""
    y "\"And then...\""
    show yuri 4b zorder 2
    y "\"We can talk about it.\""
    "Yuri handed me her poem."
    call showpoem(poem_y1)
    show yuri 4a zorder 2
    y "\"D-did you… like it?\""
    mc "\"Yeah… I really did.\""
    mc "\"It’s very… deep.\""
    "Yuri’s poem is way too smart for me."
    show yuri 2u zorder 2
    y "\"Thank you…\""
    show yuri 2f zorder 2
    y "\"I’m still thinking about your words…\""
    y "\"Darkness.\""
    y "\"Abyss.\""
    show yuri 2l zorder 2
    y "\"…and 'suicide'.\""
    mc "\"I really didn’t mean to make it that dark.\""
    show yuri 2m zorder 2
    y "\"Sometimes… dark thoughts can be beautiful too…\""
    show yuri 3n zorder 2
    y "\"S-sorry! I’m being weird again!\""
    mc "\"No, it’s fine…\""
    mc "\"Just a little… unsettling.\""
    show yuri 2d zorder 2
    y "\"I… I’ll try to be less unsettling…\""
    y "\"Please show your poem to the others too…\""
    hide yuri
    with dissolve
    jump poem_after

label poem_monika:
    show monika 1a at t11 zorder 2
    with dissolve
    m "\"Alright! Let’s see your poem.\""
    m "\"Music…\""
    m "\"Smile…\""
    show monika 1g zorder 2
    m "\"…hanging.\""
    show monika 1o zorder 2
    m "\"Hmm.\""
    mc "\"So… how bad is it?\""
    show monika 2l zorder 2
    m "\"Honestly? It might… not be that bad.\""
    mc "\"Really?\""
    show monika 3b zorder 2
    m "\"'Music' and 'smile' are great words.\""
    show monika 1m zorder 2
    m "\"But 'hanging'…\""
    mc "\"Yeah, I have no idea why I wrote that.\""
    show monika 1n zorder 2
    m "\"Well… sometimes characters in games…\""
    show monika 5a zorder 2
    m "\"{i}…freeze a little.{/i}\""
    mc "\"That sounds like a bug.\""
    show monika 1m zorder 2
    m "\"Maybe. But don’t worry — no one in this club is…\""
    show monika 5a zorder 2
    m "\"{i}...freezing.{/i}\""
    show monika 1a zorder 2
    m "\"Alright, my turn to share a poem.\""
    "Monika handed me her poem."
    call showpoem(poem_m1)
    m "\"So, what do you think?\""
    mc "\"It’s… very smart.\""
    show monika 1d zorder 2
    m "\"Is that the polite way of saying you didn’t understand it?\""
    mc "\"A little.\""
    show monika 2b zorder 2
    m "\"That’s okay.\""
    m "\"Poetry works like that sometimes.\""
    m "\"But I still liked your poem.\""
    mc "\"Even with the word 'hanging'?\""
    show monika 1m zorder 2
    m "\"Of course.\""
    m "\"Sometimes characters just… kind of...\""
    show monika 5a zorder 2
    m "\"{i}freeze.{/i}\""
    mc "\"I feel like that’s a joke I’m not getting.\""
    show monika 1l zorder 2
    m "\"Maybe~\""
    show monika 2b zorder 2
    m "\"Anyway, I think the others are waiting for you.\""
    mc "\"Yeah… time to finish my literary walk of shame.\""
    hide monika
    with dissolve
    jump poem_after


label poem_after:

    if poems_shared == 4:
        jump after_poems
    scene bg club_day with wipeleft_scene
    jump poem_menu


label after_poems:
    stop music
    scene bg club_day with wipeleft_scene
    pause(0.1)
    play music t3
    "So… I survived."
    "I showed my ‘poem’ to everyone in the club…"
    "…and somehow I still haven’t been kicked out."
    "Honestly, that already feels like a victory."
    "I looked around the room."
    "Sayori looks like she’s still thinking about my ‘masterpiece’."
    "Monika is calmly reading poems like nothing weird happened."
    "…but Yuri and Natsuki…"
    "…look like they’re sharing poems with each other right now."
    show natsuki 2s at f21 zorder 2
    show yuri 2i at t22 zorder 1
    n '"Umm… this is…"'
    show natsuki 2i at f21 zorder 2
    n '"…very long."'
    show natsuki 2i zorder 1 at t21
    show yuri 2i zorder 2 at f22
    y '"And yours… is very… short."'
    stop music
    play music t7
    show natsuki 2e zorder 2 at f21
    show yuri 2i zorder 1 at t22
    n '"That’s because I know how to write normally, not like a philosophy textbook!"'
    show natsuki 2e zorder 1 at t21
    show yuri 2k zorder 2 at f22
    y '"It’s called building atmosphere…"'
    show natsuki 2e zorder 2 at f21
    show yuri 2k zorder 1 at t22
    n '"It’s called “using way too many words.”"'
    show natsuki 2e zorder 1 at t21
    show yuri 2m zorder 2 at f22
    y '"Sometimes… simplicity can be… shallow."'
    show natsuki 1o zorder 2 at f21
    show yuri 2m zorder 1 at t22
    n '"Did you just call my poem shallow?!"'
    show natsuki 1o zorder 1 at t21
    show yuri 3n zorder 2 at f22
    y '"I… didn’t mean it like that…"'
    show natsuki 1e zorder 2 at f21
    show yuri 3n zorder 1 at t22
    n '"No, that’s exactly what you meant!"'
    show natsuki 1e zorder 1 at t21
    show yuri 3o zorder 2 at f22
    y '"I just believe… poetry can be deeper…"'
    show natsuki 1e zorder 2 at f21
    show yuri 3o zorder 1 at t22
    n '"And I think it shouldn’t sound like a boring lecture!"'
    "Oh no."
    "I recognize this moment."
    "This is the moment when a conversation turns into an argument."
    show natsuki 1e zorder 1 at t21
    show yuri 1r zorder 2 at f22
    y '"At least my poems try to say something meaningful."'
    show natsuki 2o zorder 2 at f21
    show yuri 1r zorder 1 at t22
    n '"At least mine are actually fun to read!"'
    "Yeah… they’re definitely getting angry."
    "Maybe I should do something?"
    show natsuki 2o zorder 1 at f21
    show yuri 1r zorder 2 at t22
    n '"At least I don’t use words that give [player] a heart attack!"'
    show natsuki 2o zorder 1 at t21
    show yuri 1r zorder 2 at f22
    y '"Well at least my poems show that I have some level of intelligence!"'
    "Alright."
    "Looks like I have to do something."
    "I mean, I’m the new guy here, but… maybe I can stop this argument."
    stop music fadeout 5.0
    mc '"Umm… are you two arguing… about writing styles?"'
    show natsuki 2g zorder 1 at t21
    show yuri 2f zorder 1 at t22
    "They both silently nod at me."
    mc '"How about this—I teach you how to write poems… in my style!"'
    show natsuki 1p at h21
    show yuri 3p at h22
    mc '"Then nobody will argue anymore."'
    play music t7
    show natsuki 1v at h21
    show yuri 3p zorder 1 
    n '"You seriously think I’m going to write like you?"'
    mc '"Well… yeah! It’s fun!"'
    mc '"And Sayori already tried it. She liked it!"'
    show natsuki 1v zorder 1
    show yuri 1n zorder 2 at f22
    y '"I… u-um… but… that… doesn’t make any sense…"'
    show natsuki 5p zorder 2 at f21
    show yuri 1n zorder 1 at t22
    n '"Fun?! You’re suggesting we stop thinking and just shove random words into a poem?!"'
    mc '"Exactly!"'
    mc '"See? No more arguments."'
    show natsuki 5p zorder 1 at t21
    show yuri 1o zorder 2 at f22
    y '"…But… that’s… absurd…"'
    mc '"Absurd? Perfect!"'
    mc '"Absurdity is the next big direction in poetry!"'
    show natsuki 2w zorder 2 at f21
    show yuri 1o zorder 1 at t22
    n '"You’ve completely lost your mind!"'
    show natsuki 2g zorder 1 at t21
    mc '"Lost my mind? No!"'
    mc '"I just discovered the secret: if you use random words, nobody argues—because everyone’s too shocked!"'
    "Somewhere across the room, Sayori suddenly shouted."
    s '"Haha! That’s true!"'
    show yuri 2h zorder 2 at f22
    y '"I… I don’t even know what to say…"'
    y '"This feels like… a literary crime!"'
    show natsuki 2e zorder 2 at f21
    show yuri 2h zorder 1 at t22
    n '"A literary crime?! I agree!"'
    show natsuki 5q zorder 2
    n '"…I just don’t understand how this is supposed to work!"'
    mc '"It’s simple!"'
    mc '"You take my 20 words, put them in a poem, and that’s it!"'
    mc '"No more arguing."'
    stop music fadeout 2.0
    show natsuki 5i zorder 2
    n '"Alright… you know what, Yuri?"'
    play music t8
    show natsuki 1k zorder 2
    n '"Turns out… your style is actually pretty cool."'
    n '"I could listen to your poems for the rest of my life…"'
    show natsuki 1s zorder 2
    n '"As long as I don’t have to write those stupid 20 words!"'
    show natsuki 1s zorder 1 at t21
    show yuri 1o zorder 2 at f22
    y '"…U-um… yes… I… I agree…"'
    show yuri 2l zorder 2 
    y '"Your style… is also good… and I also don’t want those 20 words…"'
    show natsuki 4b zorder 2 at f21
    show yuri 1a zorder 1 at t22
    n '"Great."'
    n '"Argument over."'
    mc '"…Okay…"'
    mc '"So I’m basically a genius mediator?"'
    s '"Haha! Yeah! You stopped the argument without even realizing how!"'
    "Nearby, I heard Monika’s voice."
    m '"Well… it did technically work."'
    m '"Even if it was… a little ridiculous."'
    hide natsuki
    hide yuri
    with dissolve
    "Great."
    "I stepped into the argument and, thanks to my incredible idea…"
    "…Yuri and Natsuki finally agreed."
    "…And in my opinion, that proves my 20-random-words style is pure genius."
    "…My brilliance truly knows no bounds."
    show monika 1a at t11 
    m '"Well then…"'
    m '"Looks like things are calm again."'
    show monika 5a
    m '"So tell me honestly… did everyone enjoy sharing poems today?"'
    show monika 5a at t22
    show sayori 1x at t21
    s '"Yeah! It was really fun!"'
    hide sayori
    show natsuki 1s at t21
    n '"Well…"'
    n '"It was… tolerable."'
    show natsuki 5n 
    n '"But some poems were weird."'
    hide natsuki
    show yuri 1b at t21
    y '"I… think it was an interesting experience…"'
    y '"Seeing how different people write poetry."'
    hide yuri
    with dissolve
    mc '"Uh… yeah, it was… fun."'
    show monika 2b at t11
    m '"Then that’s great!"'
    m '"In that case…"'
    m '"let’s do it again tomorrow."'
    m '"Write another poem and bring it to the next meeting."'
    m '"I’m sure everyone will be curious to see what you come up with."'
    show monika 2b at t22
    show sayori 1x at t21
    s '"Ooh! I want to start right now!"'
    hide sayori
    show natsuki 1s at t21
    n '"Hmph… fine."'
    hide natsuki
    show yuri 1b at t21
    y '"I’ll try to write something… worthy."'
    hide yuri
    with dissolve
    hide monika
    with dissolve
    "After the meeting ended, Sayori and I headed home."
    "Natsuki and Yuri left first, and we followed behind them."
    scene bg residential_day with wipeleft_scene
    "Nice."
    "I survived another day in the Literature Club."
    "I wrote a poem… using 20 words."
    "…and somehow people actually liked it."
    "Even more than that…"
    "I managed to stop a fight between Yuri and Natsuki."
    "Honestly… I did a pretty great job today."
    "Tomorrow I’ll write another poem."
    "And this time it’ll be even better."
    "Maybe… even 20 extremely random words."
    "…But that’s my style."
    "I’m sure tomorrow everyone will be shocked by my new masterpiece."
    "And then they’ll definitely appreciate my literary efforts."
    "…Because a genius like me can’t stay unnoticed forever."
    stop music fadeout 2.0
    scene black with fade
    "The next day..."
    scene bg club_day2 with fade
    pause(0.1)
    play music t2
    "I walk into the club and immediately see Sayori sprinting across the classroom toward me."
    show sayori 1x at t11
    s '"Oh! You’re here!"'
    s '"Perfect!"'
    s '"Listen… I have a tiny request."'
    mc '"I’m already worried."'
    s '"You walked past the store today, right?"'
    mc '"…Maybe."'
    show sayori 5a
    s '"Then you could’ve bought me cookies!"'
    mc '"No."'
    show sayori 3h
    s '"What?! Why not?!"'
    mc '"I can’t."'
    s '"But you didn’t even think about it!"'
    mc '"I did."'
    mc '"And I decided I can’t."'
    "Sayori stares at me for a few seconds, then suddenly snaps her fingers."
    show sayori 3n
    s '"Wait…"'
    show sayori 5b
    s '"You almost never have money with you, do you?"'
    mc '"..."'
    show sayori 2c
    s '"I remember!"'
    s '"Last time you tried to buy juice and checked every pocket for five minutes!"'
    mc '"I was being thorough."'
    s '"And then you said all you had was…"'
    show sayori 4s at h11
    s '"a button, an old bus ticket, and a screw."'
    mc '"It was a good screw."'
    show sayori 4l 
    s '"So that’s why you didn’t buy cookies!"'
    show sayori 1h
    s '"Did your parents not give you money again?"'
    mc '"They say if they give me money…"'
    mc '"…I end up buying very strange things."'
    s '"Like what?"'
    mc '"Well…"'
    mc '"One time I bought a cupcake-shaped magnet."'
    mc '"Then a mini notebook “for genius ideas” that I never opened."'
    mc '"And a book called “1000 Random Words for Writing Poetry.”"'
    s '"…"'
    show sayori 1o
    s '"Wait."'
    show sayori 3c
    s '"So THAT’S where your 20 words came from?!"'
    mc '"Maybe."'
    show sayori 3c at t32
    show yuri 2c at t33
    with dissolve
    y '"Hee-hee..."'
    "I noticed Yuri quietly laughing behind her book."
    "Oh no! Was she listening the whole time?"
    "I wonder if she figured out I have no money."
    "Yuri noticed us looking at her."
    show yuri 2n zorder 2 at f33
    y '"I… um…"'
    show yuri 1o zorder 2
    y '"I wasn’t eavesdropping!"'
    y '"I was just… standing here…"'
    y '"and… reading."'
    n '"Yeah right."'
    n '"Very “coincidentally” reading next to that conversation."'
    show natsuki 1i at t31
    with dissolve
    show yuri 4c
    y '"I swear I wasn’t eavesdropping!"'
    show yuri 4c zorder 1 at t33
    show natsuki 1k zorder 2 at f31
    n '"Honestly, I’m not even surprised."'
    show natsuki 5k zorder 2
    n '"To be fair, I kinda get why nobody gives you money."'
    mc '"Hey."'
    show natsuki 5e zorder 2
    n '"You literally just admitted you bought a book of random words for your poems."'
    mc '"That was a strategic purchase."'
    show natsuki 5g zorder 2
    n '"Whatever. Here."'
    "Natsuki tosses a cookie to Sayori."
    show natsuki 5g zorder 1 at t31
    show sayori 1n zorder 2 at f32
    s '"Ooooh!!"'
    show sayori 4r at h32
    s '"A cookie!!"'
    s '"Natsuki, you’re the best!"'
    show yuri 2d zorder 1 
    "Sayori happily munches on her cookie."
    show sayori 4r zorder 1 at t32
    show natsuki 2l zorder 2 at f31
    n '"Don’t get too excited."'
    n '"I just don’t want to watch you beg food from someone whose pockets are full of…"'
    show natsuki 4z zorder 2
    n '"screws and buttons."'
    "Great."
    "The first thing that happened in the club today—"
    "I was publicly exposed as the broke guy."
    "…and now everyone knows my poetic style comes from the book \"1000 Random Words for Writing Poetry.\""
    "What a fantastic start to the day."
    "We chatted for a bit longer, but suddenly Monika walks in, slightly out of breath."
    show sayori 4r at t41
    show yuri 2d at t44
    show natsuki 4a at t43
    show monika 1d at t42
    with dissolve
    m '"Hi everyone! Sorry I’m late."'
    mc '"Oh… Monika! You made it!"'
    show sayori 1c zorder 2 at f41
    s '"Hi! Why are you late?"'
    show sayori 1c zorder 1 at t41
    show monika 1g zorder 2 at f42
    m '"Um… sorry, I was practicing the piano and got so into it that I didn’t hear the bell."'
    show monika 1g zorder 1 at t42
    show yuri 2m zorder 2 at f44
    y '"Wow, Monika, you play piano on top of running the club?"'
    y '"That’s really impressive."'
    show monika 1l zorder 2 at f42
    show yuri 2m zorder 1 at t44
    m '"Don’t set your expectations too high, it’s hardly worth calling it playing."'
    show monika 2a zorder 2
    m '"But I promise that once I get a little better, I’ll play something for you all."'
    show monika 2a zorder 1 at t42
    show sayori 4x zorder 2 at f41
    s '"We’ll all be waiting, Monika! No pressure!"'
    show sayori 4x zorder 1 at t41
    show natsuki 2s zorder 2 at f43
    n '"Hmm… interesting."'
    show natsuki 2h zorder 2
    n '"[player], do you even know what a piano is?"'
    mc '"Of course!"'
    mc '"A piano is that wooden thing with strings."'
    mc '"You pluck the strings and music comes out."'
    mc '"Um… wait…"'
    mc '"A wooden thing with strings… that’s a flute!"'
    mc '"And a piano is the thing you blow into!"'
    show natsuki 4p at d43
    show sayori 1l at d41
    show yuri 2q at d44
    show monika 1m at d42
    s '"…Umm… close enough."'
    show sayori 1l zorder 1 at t41
    show yuri 2f zorder 2 at f44
    y '"…So now you think a piano is a wind instrument and a flute has strings?!"'
    mc '"Well… music is complicated."'
    mc '"Wait… if a piano isn’t something you blow into… then where do you blow?"'
    show yuri 1w zorder 2
    y '"Y-you don’t blow into it…!"'
    mc '"Alright… then another question."'
    mc '"If you can’t blow into a piano and you can’t pluck the strings…"'
    mc '"Then how does it even work?!"'
    show yuri 1w zorder 1 at t44
    show sayori 4r zorder 2 at f41
    s '"Hahaha! [player], are you seriously trying to understand music right now?"'
    show yuri 1o zorder 2 at f44
    show sayori 4r zorder 1 at t41
    y '"I… I don’t even know how to explain this…"'
    mc '"Okay… then answer honestly…"'
    mc '"Does the piano even exist, or are you all messing with me?"'
    show yuri 1n zorder 1 at t44
    show natsuki 1v at h43
    n '"[player]!!! SHUT UP!!! I CAN’T TAKE THIS MADNESS ANYMORE!!!"'
    show monika 2l zorder 2 at f42
    m '"Haha! Well then… Yesterday we spent a little too long on poems, so today we’ll start sharing them earlier than usual."'
    mc '"Um… earlier?"'
    show monika 2l zorder 1 at t42
    show sayori 1x zorder 2 at f41
    s '"Yep! That means we get to read your 20 random words right now, [player]!"'
    mc '"…Okay…"'
    show monika 4b zorder 2 at f42
    show sayori 1x zorder 1 at t41
    m '"Great! Then let’s start right away so we can have a productive day."'
    show monika 4b zorder 1 at t42
    show natsuki 5b zorder 2 at f43
    n '"Hmm… productive? With this guy?"'
    mc '"H-hey… I’m very productive!"'
    show natsuki 5b zorder 1 at t43
    show sayori 4x zorder 2 at f41
    s '"Yeah yeah, [player], today we’re definitely going to laugh!"'
    hide sayori
    hide natsuki
    hide yuri 
    hide monika
    with dissolve
    "Everyone went to their desks to grab their poems, and I followed their example."
    "This time I really wanted to surprise everyone with my masterpiece."
    "No, I didn’t change my style—I tried to do something greater."
    "Instead of the usual 20 words, I attempted to write 21 words."
    "And I tried. I really did."
    "For a whole four minutes."
    "But unfortunately it didn’t work out, so I wrote 20 words for each girl like I always do."
    "I can’t imagine what I’d do without the book \"1000 Random Words for Writing Poetry.\""
    "That was honestly the best investment I’ve ever made."
    "Alright, time to finally show everyone my creation."
    stop music fadeout 2.0
    scene bg club_day with wipeleft_scene
    pause(0.1)
    play music t5
label poem_sharing2:

    $ sayori2_done = False
    $ natsuki2_done = False
    $ yuri2_done = False
    $ monika2_done = False
    $ poems2_shared = 0

    jump poem_menu2

label poem_menu2:
    if poems2_shared == 0:
        "Who will be the first lucky person to witness my masterpiece?"
    elif poems2_shared == 1:
        "Who will be the next to behold my miracle creation?"
    elif poems2_shared == 2:
        "Alright... who gets the honor of seeing this work of art?"
    elif poems2_shared == 3:
         "This time I’ll definitely shock someone with my masterpiece."
    menu:

        "Sayori" if not sayori2_done:
            $ sayori2_done = True
            $ poems2_shared += 1
            jump poem2_sayori

        "Natsuki" if not natsuki2_done:
            $ natsuki2_done = True
            $ poems2_shared += 1
            jump poem2_natsuki

        "Yuri" if not yuri2_done:
            $ yuri2_done = True
            $ poems2_shared += 1
            jump poem2_yuri

        "Monika" if not monika2_done:
            $ monika2_done = True
            $ poems2_shared += 1
            jump poem2_monika


label poem2_sayori:
    show sayori 1a at t11 zorder 2
    with dissolve
    s '"Oh! [player], let me read your poem first!"'
    show sayori 2k
    s '"Hmm…"'
    show sayori 2a
    s '"You know, I like this even more than yesterday!"'
    mc '"Really?"'
    show sayori 2l
    s '"Yes! It’s still a bit… quirky…"'
    show sayori 2a
    s '"But this time the words feel… happier!"'
    mc '"Well… I tried."'
    mc '"By the way, I even tried writing 21 words instead of 20."'
    show sayori 1o
    s '"Really?!"'
    mc '"Yeah… but I couldn’t do it."'
    mc '"I counted three times, and each time it still came out as 20."'
    show sayori 4s
    s '"Ha-ha!"'
    show sayori 3x
    s '"I’m proud of you, [player]!"'
    s '"You’re really trying!"'
    "Perfect. The plan worked."
    "Even if I didn’t write 21 words…"
    "Sayori still sees it as an achievement."
    s '"Alright! Now it’s my turn!"'
    call showpoem(poem_s2)
    mc '"Oh…"'
    mc '"This poem sounds very… Sayori-ish."'
    show sayori 3o
    s '"Eh?!"'
    mc '"Well… it’s cute, a little weird…"'
    mc '"And somehow makes me smile."'
    show sayori 3q
    s '"Hee-hee! Thanks!"'
    "Sometimes I think Sayori could write a poem in literally two words…"
    "And it would still work."
    show sayori 1x
    s '"Alright, go show your masterpiece to the others."'
    show sayori 1r
    s '"I hope it makes them as happy as it made me."'
    hide sayori
    with dissolve
    jump poem_after2


label poem2_natsuki:
    show natsuki 5h at t11 zorder 2
    with dissolve
    n '"Come on, hand it over already."'
    show natsuki 2s 
    n '"Hmm."'
    show natsuki 2n
    n '"Well… I didn’t expect anything else from you."'
    mc '"Is that a compliment?"'
    n '"No."'
    n '"But not exactly an insult either."'
    mc '"By the way, I tried to write 21 words."'
    show natsuki 4c
    n '"…What?"'
    mc '"But I couldn’t do it."'
    show natsuki 5y
    n '"Wow."'
    n '"Aren’t you trying a bit too hard?"'
    n '"Adding just one more word… that’s a huge effort!"'
    mc '"Hey, it’s actually a serious poetic challenge."'
    show natsuki 2l
    n '"No one doubts it’s tough for you."'
    n '"Alright, here’s my poem."'
    call showpoem(poem_n2)
    mc '"Hmm…"'
    mc '"Not a bad poem."'
    mc '"But it feels like I tried harder today."'
    show natsuki 1p
    n '"WHAT?!"'
    mc '"Well… at least I tried to write 21 words."'
    show natsuki 1v at h11
    n '"Are you seriously comparing that to a real poem?!"'
    mc '"I’m just trying not to focus on the {i}small stuff{/i}."'
    show natsuki 2s 
    n '"…"'
    n '"…"'
    show natsuki 2h
    n '"…"'
    show natsuki 1v at h11
    n '"YOU JUST CALLED ME SMALL STUFF?!"'
    mc '"No! I meant… poetic small stuff!"'
    show natsuki 4o
    n '"Say that one more time and you’re out of here."'
    mc '"Sorry, Natsuki, that’s not what I meant at all."'
    show natsuki 4q
    n '"Alright."'
    n '"Sometimes it feels like you’re trying to annoy me on purpose!"'
    mc '"No, not at all."'
    show natsuki 4m
    n '"Fine, go show this poem to someone else too, so I’m not the only one suffering."'
    "From now on, talking to Natsuki means I’ll have to choose my words carefully."
    hide natsuki
    with dissolve
    jump poem_after2


label poem2_yuri:
    show yuri 1f at t11 zorder 2
    with dissolve
    y '"Um… can I read it?"'
    show yuri 1g
    y '"Hmm…"'
    show yuri 2f
    y '"I… hope over time you improve your style."'
    mc '"That sounds like a polite “this is weird”."'
    show yuri 3n
    y '"N-no! I just think you’re still finding your way…"'
    mc '"I see."'
    mc '"By the way, I tried to write 21 words."'
    show yuri 2e
    y '"Really?"'
    mc '"But I couldn’t do it."'
    show yuri 2m
    y '"I’m glad you’re trying to improve your style."'
    mc '"Can I read your poem now?"'
    show yuri 2b
    y '"Yes, of course, I’m curious what you think of it."'
    call showpoem(poem_y2)
    "Oh no."
    "Too many complicated words."
    "I don’t understand anything again."
    mc '"Hmm…"'
    mc '"Very… uh… atmospheric."'
    show yuri 1f
    y '"Atmospheric?"'
    mc '"Yes."'
    mc '"I didn’t fully get the meaning…"'
    mc '"But the atmosphere was really clever."'
    y '"Clever… atmosphere?"'
    mc '"Yes."'
    mc '"I think my brain just isn’t ready for this level yet."'
    show yuri 4b
    y '"I… I’m glad you liked it."'
    show yuri 4a
    y '"I hope I can write a more understandable poem for you."'
    mc '"That would be great, Yuri."'
    "Even if Yuri writes an easier poem, I probably still won’t understand it."
    "My brain can’t handle that many smart words."
    show yuri 1b
    y '"Alright, go show your poem to the others too, so they can share their thoughts."'
    hide yuri
    with dissolve
    jump poem_after2


label poem2_monika:
    show monika 1a at t11 zorder 2
    with dissolve
    m '"Alright, [player], let’s see it!"'
    show monika 1k
    m '"Ha-ha…"'
    m '"I’m glad you’re trying to write poems."'
    mc '"I even tried writing 21 words."'
    show monika 1e
    m '"Really?"'
    mc '"But I couldn’t do it."'
    show monika 2b
    m '"Still…"'
    m '"I’m really glad you’re putting effort into the club."'
    "Perfect."
    "Even my failure feels like an achievement."
    m '"Okay, now if you don’t mind, read my poem."'
    call showpoem(poem_m2)
    mc '"Oh…"'
    mc '"This poem feels… very presidential."'
    show monika 3d
    m '"Presidential?"'
    mc '"Well… it sounds like everything’s under control."'
    show monika 3l
    m '"Ha-ha! Thanks, [player]."'
    m '"It’s my signature style, and I’m proud of it."'   
    show monika 5a
    m '"But, obviously, it doesn’t compare to yours."'
    "I couldn’t tell if that was a compliment or an insult."
    "I’ll assume it’s the first one."
    "Monika writes poems like she already knows the right answer."
    "Maybe that kind of talent is reserved only for a president."
    show monika 2b
    m '"Alright, now that we’re done, I think it’s time you visit the others."'
    show monika 5a
    m '"But, obviously, it doesn’t compare to yours."'
    "I couldn’t tell if that was a compliment or an insult."
    "I’ll assume it’s the first one."
    "Monika writes poems like she already knows the right answer."
    "Maybe that kind of talent is reserved only for a president."
    show monika 2b
    m '"Alright, now that we’re done, I think it’s time you visit the others."'
    show monika 5a
    m '"You really gave it your all today, and I’m proud of you."'
    mc '"Thanks, Monika, I’ll keep trying to impress you."'
    show monika 1j
    m '"Hee-hee."'
    hide monika
    with dissolve
    jump poem_after2        

label poem_after2:
    if poems2_shared == 4:
        jump after_poems2
    jump poem_menu2


label after_poems2:
    stop music
    scene bg club_day with wipeleft_scene
    pause(0.1)
    play music t3
    "Well…"
    "Looks like I survived this day again."
    "I shared my twenty words."
    "And, surprisingly, no one has kicked me out of the club yet."
    "Even more — some of them actually said I’m trying."
    "By poetry standards, that counts as a win."
    "Although…"
    "I still worry a little that someday they’ll discover the truth."
    "That all my poems are written with the same principle:"
    '"Alright, which words haven’t I used yet?"'
    show monika 4b at t11 zorder 2
    with dissolve
    m '"Okay, everyone!"'
    m '"Since we’ve finished sharing our poems…"'
    m '"We still have one unfinished matter."'
    show monika 4b at t22 zorder 1
    show sayori 1x at t21 zorder 2
    with dissolve
    s '"Oh! Right!"'
    show monika 4b at t32 zorder 1
    show sayori 1x at t31 zorder 1
    show natsuki 3c at t33 zorder 2
    with dissolve
    n '"Hmm? What unfinished matter?"'
    show monika 4b at t42 zorder 1
    show sayori 1x at t41 zorder 1
    show natsuki 3c at t43 zorder 1
    show yuri 1f at t44 zorder 2
    with dissolve
    y '"Does this… have to do with the festival?"'
    show yuri 1f zorder 1
    show monika 4a zorder 2
    m '"Exactly!"'
    m '"Sayori and I thought a bit…"'
    m '"And we decided that at the festival, each of us will read our poems on stage."'
    show monika 4a zorder 1
    show yuri 3p at h44
    show natsuki 1p at h43 
    y '"W-what…?"'
    show natsuki 1e zorder 2 at f43
    n '"…Are you serious right now?"'
    show natsuki 1e zorder 1 at t43
    show yuri 3o zorder 2 at f44
    y '"I… I don’t think I can perform in front of people…"'
    y '"Reading poems aloud… in front of an audience… it’s really…"'
    y '"…hard."'
    show natsuki 2e zorder 2 at f43
    show yuri 3o zorder 1 at t44
    n '"And I’m not going to read my poems in front of a bunch of strangers either!"'
    n '"They’re private, okay?!"'
    show natsuki 4e
    n '"And {i}HIS{/i} definitely isn’t going on stage!"'
    mc '"Hey!"'
    n '"After his twenty words, people will think our club is some kind of joke!"'
    mc '"First, that’s poetic minimalism."'
    mc '"Second, if needed… I can read them very slowly."'
    mc '"Then the performance would last about ten minutes."'
    show natsuki 4e zorder 1 at t43
    show sayori 2r zorder 2 at f41
    s '"Ha-ha-ha!"'
    show sayori 2r zorder 1 at t41
    show natsuki 4p zorder 2 at f43
    n '"THAT’S NOT HOW IT WORKS!"'
    show natsuki 4p zorder 1 at t43
    show monika 2i zorder 2 at f42
    m '"Guys, guys."'
    m '"I know you’re worried."'
    m '"But we’ve already discussed everything."'
    m '"Everyone will perform."'
    show monika 2a zorder 2 
    m '"Each of us has our own writing style, and that’s what makes our club interesting."'
    show monika 2a zorder 1 at t42
    show yuri 1h zorder 2 at f44
    y '"I… think… that makes sense…"'
    show yuri 1h zorder 1 at t44
    show natsuki 1r zorder 2 at t43
    n '"Tch…"'
    n '"Alright…"'
    n '"But if anyone laughs, I’m just walking off stage."'
    show natsuki 1r zorder 1 at t43
    show monika 2b zorder 2 at f42
    m '"Everything will be fine!"'
    m '"It’s settled then!"'
    m '"Tomorrow we’ll rehearse the poetry readings."'
    m '"Everyone just reads their poem to the club."'
    m '"And don’t worry — no need to write anything new."'
    show monika 2b zorder 1 at t42
    show natsuki 1q zorder 2 at f43
    n '"Phew… thank goodness."'
    n '"I couldn’t handle another twenty words."'
    mc '"Hey!"'
    mc '"By the way, writing twenty words is serious business."'
    mc '"Sometimes you even have to cross out the twenty-first word."'
    show natsuki 1q zorder 1 at t43
    show sayori 2j zorder 2 at f41
    s '"W-wait…"'
    s '"So you wrote twenty-one words…"'
    s '"…and then removed one?"'
    mc '"Of course."'
    mc '"A true poet must know how to sacrifice words."'
    show sayori 2j zorder 1 at t41
    show yuri 1j zorder 2 at f44
    y '"That’s… a rather unusual approach…"'
    show yuri 1j zorder 1 at t44
    show natsuki 2i zorder 2 at f43
    with dissolve
    n '"You just admitted you can’t count to twenty."'
    mc '"Not true."'
    mc '"I can."'
    mc '"It’s just that twenty-one sounds too long."'
    show natsuki 2r zorder 2 
    n '"I can’t listen to this anymore…"'
    show natsuki 2r zorder 1 at t43
    show monika 2l zorder 2 at f42
    m '"Alright, alright! That’s really it for today!"'
    hide sayori
    hide natsuki
    hide yuri
    hide monika
    with dissolve
    "The club gradually begins to empty."
    "Sayori waves at me cheerfully."
    "Yuri carefully packs her things."
    "Natsuki mutters something under her breath."
    "And Monika looks… very satisfied."
    "Festival."
    "Stage."
    "Public reading."
    "And… my twenty words."
    "The more I think about it…"
    "the more I realize one simple thing."
    "I should be prepared ahead of time."
    "In case I need to stretch those twenty words over ten minutes."
    "Alright."
    "Tomorrow is rehearsal."
    "I hope no one asks me to explain the meaning of my poem."
    "The day comes to an end."
    "I leave the club and head home."
    "Tomorrow… will be interesting."
    stop music fadeout 2.0
    scene black with fade
    "The next day..."
    scene bg corridor with fade
    "The next day, I return to the club."
    "Today is the day."
    "Rehearsal for the festival performance."
    "Honestly, I’m a little nervous."
    "But if everything goes as planned, I’ll just read twenty words."
    "It can’t be that hard."
    play sound closet_open
    scene bg club_day2 with fade
    play music t2
    pause (0.1)
    mc '"Hello everyone."'
    show sayori 1x at t11
    with dissolve
    s '"[player], you’re here!"'
    show sayori 1x at t41
    show monika 2b at t42
    with dissolve
    m '"Great, now everyone’s here."'
    show yuri 1b at t44
    with dissolve
    y '"Good afternoon…"'
    show natsuki 3d at t43
    with dissolve
    n '"Oh, look, our star speaker has arrived."'
    mc '"If you’re going to mention the twenty words again—"'
    show natsuki 3d zorder 2 at f43
    n '"Of course, the twenty words!"'
    show natsuki 3q zorder 2
    n '"I’m just trying to imagine how it’s going to look at the festival."'
    show natsuki 3h zorder 2
    n '"«First word…»"'
    n "{i}(pause){/i}"
    n '"«Second word…»"'
    n "{i}(pause){/i}"
    n '"«Third word…»"'
    mc '"By the way, that’s called a dramatic pause."'
    show natsuki 5i zorder 2
    n '"This happens when a poem ends too early."'
    show natsuki 5i zorder 1 at t43
    show yuri 2m zorder 2 at f44
    y '"W-well… maybe… short poems can also be very expressive…"'
    show yuri 2m zorder 1 at t44
    show natsuki 5b zorder 2 at f43
    n '"Yuri, you’re defending twenty words right now."'
    show natsuki 5b zorder 1 at t43
    show yuri 2h zorder 2 at f44
    y '"I’m just trying to be polite…"'
    show yuri 2h zorder 1 at t44
    show monika 2l zorder 2 at f42
    m '"Alright, alright."'
    show monika 4b zorder 2
    m '"Today we’re just going to practice."'
    m '"Imagine we are already at the festival, reading our poems in front of an audience."'
    show monika 4b zorder 1 at t42
    show sayori 1l zorder 2 at f41
    s '"I’m a little nervous…"'
    show sayori 1l zorder 1 at t41
    show yuri 2o zorder 2 at f44
    y '"Me too…"'
    show yuri 2o zorder 1 at t44
    show natsuki 1r zorder 2 at f43
    n '"Tch."'
    n '"If anyone laughs, I’ll leave immediately."'
    mc '"Then I better go last."'
    show natsuki 5b zorder 2 
    n '"No, then you better not perform at all."'
    show natsuki 5b zorder 1 at t43
    show monika 2l zorder 2 at f42
    m '"Ha-ha!"'
    m '"Okay, let’s begin."'
    show monika 2l zorder 1 at t42
    show sayori 1x zorder 2 at f41
    s '"Alright… I’ll try first!"'
    show sayori 1x at t11
    hide natsuki
    hide yuri 
    hide monika
    with dissolve
    "Sayori steps slightly forward and begins reading her poem."
    "She reads her poem a little nervously…"
    "But her voice sounds warm and sincere."
    "It’s like listening to a sunny day."
    "Even if the words are sometimes a little strange, they still work."
    show sayori 1x at t41
    show monika 3a at t42
    with dissolve
    m '"Excellent, Sayori!"'
    show yuri 1b at t44
    with dissolve
    y '"That was very sweet…"'
    show natsuki 2n at t43
    with dissolve
    n '"Well… not bad."'
    show sayori 4s zorder 2 at f41
    s '"Thank you!"' 
    show sayori 4s zorder 1 at t41
    show natsuki 2s zorder 2 at f43
    n '"Alright, now it’s my turn."'
    hide sayori
    hide yuri
    hide monika
    with dissolve
    show natsuki 2s at t11
    "Natsuki reads in a completely different style."
    "Her poem sounds sharp and precise."
    "It’s like every word is deliberately placed in its spot."
    "It’s sometimes hard to believe that such poems are written by someone who argues with me every day."
    show natsuki 2s at t43
    show sayori 4m at t41
    with dissolve
    s '"Ooo!"'
    show yuri 1b at t44
    with dissolve
    y '"Very expressive…"'
    show monika 2b at t42
    with dissolve
    m '"Great job!"'
    mc '"Not bad."'
    show natsuki 2c zorder 2 at f43
    n '"«Not bad»?!"'
    mc '"I didn’t say I tried harder."'
    show natsuki 2c zorder 1 
    show natsuki 2e zorder 2
    n '"Did you say that on purpose?!"'
    show natsuki 2e zorder 1 at t43
    show monika 1k zorder 2 at f42
    m '"Alright, calm down."'
    show monika 1k zorder 1 at t42
    show yuri 2f zorder 2 at f44
    y '"I… will try next."'
    show yuri 2k at t11
    hide sayori
    hide natsuki
    hide monika
    with dissolve
    "Yuri reads her poem as if telling a secret."
    "Her voice is calm, and the words sound very…"
    "very smart."
    "So smart that I barely understand anything again."
    "But it still sounds impressive."
    show yuri 2o at t44
    show monika 4b at t42
    with dissolve
    m '"That was wonderful."'
    show sayori 4q at t41
    with dissolve
    s '"Very beautiful!"'
    show natsuki 1s at t43
    n '"Hmm."'
    show natsuki 1t
    n '"Alright, that wasn’t bad."'
    show yuri 2q zorder 2 at f44
    y '"Th-thank you…"'
    show yuri 2q zorder 1 at t44
    show monika 4b zorder 2 at f42
    m '"Then it’s my turn!"'
    show monika 3a at t11
    hide sayori
    hide natsuki
    hide yuri
    with dissolve
    "Monika reads as if she has performed a hundred times already."
    "Her voice is calm and confident."
    "Honestly, if I heard this on stage, I’d think she’s a professional."
    show monika 3a at t42
    show sayori 1x at t41
    with dissolve
    s '"Wow!"'
    show yuri 1b at t44
    with dissolve
    y '"Very impressive…"'
    show natsuki 2a at t43
    with dissolve
    n '"Of course."'
    n '"After all, she’s the club president."'
    show monika 4b zorder 2 at f42
    m '"Alright! [player], now it’s your turn."'
    show monika 4b zorder 1 at t42
    show natsuki 2n zorder 2 at f43
    n '"Oh no…"'
    show natsuki 2n zorder 1 at t43
    show sayori 3d zorder 2 at f41
    s '"Good luck!"'
    show sayori 3d zorder 2 at t41
    "Alright."
    "This is my moment."
    "I take a deep breath."
    "I need to read slowly."
    "Very slowly."
    "With expression."
    mc '"Sun…"'
    mc "{i}(dramatic pause){/i}"
    mc '"clouds…"'
    mc "{i}(another pause){/i}"
    mc '"wind…"'
    mc "{i}(a very long pause, as if many more words passed){/i}"
    "I put maximum emotion into every word."
    "As if this were the finale of an epic poem."
    "Twenty words."
    "Twenty little masterpieces."
    mc '"...hope."'
    "I finished."
    "I gave it my all."
    "Completely."
    show sayori 4s zorder 2 at f41
    s '"[player], you really made a dramatic pause between every word!"'
    show sayori 4s zorder 1 at t41
    show yuri 1b zorder 2 at f44
    y '"That was… very… unusual…"'
    show yuri 1b zorder 1 at t44
    show monika 4b zorder 2 at f42
    m '"Honestly, I’m impressed with your confidence."'
    show monika 4b zorder 1 at t42
    show natsuki 4n zorder 2 at f43
    n '"I can’t take it anymore…"'
    show natsuki 4e zorder 2
    n '"That was the longest twenty-word performance in history!"'
    mc '"Thanks, I try."'
    "Honestly, I think the festival could go very interestingly."
    show natsuki 4e zorder 1 at t43
    show monika 4b zorder 2 at f42
    m '"Alright! I think this was a great rehearsal."'
    m '"What do you all think?"'
    show sayori 5a zorder 2 at f41
    s '"I was a little scared, but it was actually fun!"'
    show sayori 5a zorder 1 at t41
    show yuri 2w zorder 2 at f44
    y '"I’m still a little nervous about the real performance…"'
    show yuri 1q zorder 2 
    y '"But I think today’s rehearsal helped."'
    show yuri 1q zorder 1 at t44
    show natsuki 5q zorder 2 at f43
    n '"Hmm. Well… it was okay."'
    show natsuki 4n zorder 2 
    n '"Except for the longest twenty-word performance."'
    show natsuki 4n zorder 1 at t43
    show monika 3a zorder 2 at f42
    m '"Alright, everyone, let’s move on to the next topic."'
    m '"We need to assign tasks for the weekend to prepare for the festival."'
    show monika 3b zorder 2
    m '"Sayori and I have already decided to handle the flyers."'
    show monika 3b zorder 1 at t42
    show sayori 3a zorder 2 at f41
    s '"Yes! We’ll hand them out to everyone!"'
    show sayori 3a zorder 1 at t41
    show natsuki 4l zorder 2 at f43
    n '"I’ll take care of the cupcakes."'
    show natsuki 4y zorder 2 
    n '"And I won’t trust them to anyone."'
    mc '"Sounds like a challenge."'
    show natsuki 4b zorder 2
    n '"That sounds like a warning."'
    show natsuki 4b zorder 1 at t43
    show monika 3a zorder 2 at f42
    m '"Yuri?"'
    show monika 3a zorder 1 at t42
    show yuri 1h zorder 2 at f44
    y '"I… think…"'
    show yuri 2b zorder 2
    y '"I could handle the festival atmosphere."'
    y '"Decorations, arrangements… maybe scented candles."'
    show yuri 2b zorder 1 at t44
    show sayori 4x zorder 2 at f41
    s '"Ooo!"'
    s '"That sounds beautiful!"'
    show sayori 4x zorder 1 at t41
    show monika 2b zorder 2 at f42
    m '"Then that only leaves [player]."'
    m '"Honestly… Natsuki and Yuri have quite a lot of work."'
    m '"Maybe you could help one of them."'
    m '"Natsuki, do you mind if [player] helps you with baking?"'
    show monika 2b zorder 1 at t42
    show natsuki 1p zorder 2 at f43
    n '"NO."'
    show natsuki 1p zorder 1 at t43
    show monika 1i zorder 2 at f42
    m '"Oh…"'
    show monika 1i zorder 1 at t42
    show natsuki 4b zorder 2 at f43
    n '"Absolutely not."'
    n '"I won’t let them even touch a spoon."'
    mc '"Hey!"'
    show natsuki 3n zorder 2 
    n '"I can already see how this will go."'
    n '"{i}Natsuki, I added a bit of sugar!{/i}"'
    n '"{i}How much?{/i}"'
    n '"{i}I don’t know… until the bag ran out.{/i}"'
    mc '"That was just once."'
    show natsuki 3b zorder 2
    n '"That was with salt."'
    mc '"Details."'
    show natsuki 3b zorder 1 at t43
    show monika 3b zorder 2 at f42
    m '"Then… Yuri?"'
    m '"Do you mind if [player] helps you?"'
    show monika 3b zorder 1 at t42
    show yuri 1v zorder 2 at f44
    y '"Oh…"'
    y '"I… appreciate the offer…"'
    show yuri 2s zorder 2 
    y '"But I don’t have that much work."'
    y '"I think… I can manage on my own."'
    show yuri 2s zorder 1 at t44
    show monika 3p zorder 2 at f42
    m '"I understand."'
    show monika 4b zorder 2 
    m '"But you know what?"'
    m '"I still have one task for you."'
    mc '"Really?"'
    show monika 3a zorder 2
    m '"Of course, you can hope and believe in the girls."'
    m '"And then we’ll succeed."'
    mc '"So… my duty is to stay home and support you morally?"'
    m '"Exactly!"'
    show monika 3a zorder 1 at t42
    show sayori 2r zorder 2 at f41
    s '"That’s a very important job!"'
    show sayori 2r zorder 1 at t41
    show natsuki 1l zorder 2 at f43
    n '"Yes."'
    show natsuki 1n zorder 2
    n '"Just please don’t support us in the kitchen."'
    show yuri 2c 
    "Great."
    "I’ve just been officially assigned…"
    "a professional hope-giver."
    "I wonder if I can write a poem about it."
    "Although, that’s already five words."
    "And I’m trying to stay within twenty."
    show natsuki 1n zorder 1 at t43
    show monika 2b zorder 2 at f42
    m '"Alright, I think that’s enough for today."'
    m '"We worked well, thank you all for the rehearsal!"'
    show monika 2b zorder 1 at t42
    show sayori 4r zorder 2 at f41
    s '"Yes, it was fun!"'
    show sayori 4r zorder 1 at t41
    show yuri 2b zorder 2 at f44
    y '"Thank you for today…"'
    show yuri 2b zorder 2 at t44
    show natsuki 2a zorder 2 at f43
    n '"Hmm. Well… see you at the festival."'
    mc '"Of course."'
    mc '"I will… hope."'
    mc '"And believe."'
    show natsuki 2n zorder 2
    n '"Try not to overdo it."'
    show natsuki 2n zorder 1 at t43
    show sayori 2x zorder 2 at f41
    s '"Bye everyone!"'
    s '"See you on Monday!"'
    show sayori 2x zorder 1 at t41
    show yuri 1b zorder 2 at f44
    y '"Goodbye…"'
    show yuri 1b zorder 1 at t44
    show natsuki 2a zorder 2 at f43
    n '"Bye."'
    show natsuki 2a zorder 1 at t43
    show monika 4b zorder 2 at f42
    m '"Have a great weekend everyone."'
    "One by one, everyone leaves the club."
    hide sayori
    hide natsuki
    hide yuri
    hide monika
    with dissolve
    "After a few seconds, I am left alone in the room."
    scene bg residential_day with wipeleft_scene
    "So."
    "Everyone has an important task."
    "Monika and Sayori are making flyers."
    "Natsuki is baking cupcakes."
    "Yuri is preparing the festival atmosphere."
    "And I…"
    "…must hope."
    "And believe."
    "It’s a very responsible task."
    "It cannot be taken lightly."
    "But besides that, I have another duty."
    "My poem."
    "I must read it at the festival in front of the real audience."
    "So, I need to rehearse at home once more."
    "Sun…"
    "{i}(pause){/i}"
    "clouds…"
    "{i}(pause){/i}"
    "wind…"
    "{i}(a very long pause){/i}"
    "…hope."
    "Yes."
    "I need to work on the pauses."
    "I think the third pause wasn’t dramatic enough."
    "The festival will be difficult."
    "But if I give it my all, I can perfectly read twenty words."
    "It will be interesting."
    stop music fadeout 2.0
    scene black with fade
    "On Sunday…"
    scene bg residential_day with wipeleft_scene
    pause(0.1)
    play music t6
    "Today is Sunday."
    "The last day before the festival."
    "Honestly, yesterday I gave it my all."
    "I hoped."
    "I believed."
    "Hoped very strongly."
    "And believed very strongly."
    "Probably no one in human history has hoped and believed as hard as I did yesterday."
    "I need to remember what everyone is doing."
    "Monika and Sayori are making flyers."
    "I remember that for sure."
    "And also…"
    "Yuri is baking cupcakes."
    "And Natsuki is creating the festival atmosphere."
    "Yes."
    "Everything seems correct."
    "I hope I didn’t mix anything up."
    "Anyway, I need to continue my important mission."
    "Hope and believe."
    "On the way, I decide to check on Sayori."
    "If she’s home, I can see how the flyers are going."
    scene bg house with wipeleft_scene
    mc '"Sayori?"'
    show sayori 1ba at t11
    with dissolve
    s '"[player]!"'
    s '"You came!"'
    mc '"How are the flyers coming along?"'
    show sayori 2bx
    s '"We’ve almost finished everything with Monika!"'
    s '"She worked really hard!"'
    s '"And I worked hard too!"'
    s '"I barely got distracted at all!"'
    mc '"That’s impressive."'
    mc '"And what are you going to do today?"'
    show sayori 1bb
    s '"Well…"'
    show sayori 1bd
    s '"First, I need to take care of some chores."'
    s '"Then I’m just going to relax and..."'
    show sayori 2bl
    s '"{i}...hang out.{/i}"'
    mc '"Sounds like a good plan."'
    show sayori 1by
    s '"Yeah!"'
    mc '"Then good luck."'
    mc '"I have a very important day today."'
    show sayori 2bc
    s '"Really?"'
    s '"What are you going to do?"'
    mc '"Hope and believe."'
    show sayori 2bx
    s '"Then good luck to you too!"'
    hide sayori
    with dissolve
    "After that, I continue my day."
    "I need to focus."
    "Because my task is really important."
    "I hope Yuri will bake excellent cupcakes."
    "And I believe Natsuki will create a wonderful festival atmosphere."
    scene bg bedroom with fade
    "Yes."
    "Today was a very productive day."
    "I hoped."
    "I believed."
    "I gave it my all."
    scene bg bedroom with fade
    "By evening, I feel tired."
    "Hoping and believing all day is quite hard work."
    "But tomorrow, the festival finally begins."
    "And then, I will read my poem."
    "Sun."
    "Clouds."
    "Wind."
    "…hope."
    "I hope the pauses will be perfect."
    "Tomorrow everything will be decided."
    stop music fadeout 3.0
    scene black with fade
    "On the day of the festival..."
    scene bg residential_day with wipeleft_scene
    "Morning."
    "Festival day."
    "I wake up feeling completely confident."
    "Today everything will go perfectly."
    "I’m well-prepared."
    "I trained."
    "I rehearsed."
    "I hoped."
    "I believed."
    "And most importantly…"
    "I perfected the pauses."
    "Today I will read my poem."
    "With expression."
    "With drama."
    "With pauses."
    "Very long pauses."
    "With these thoughts, I head to school."
    scene bg club_day with wipeleft_scene
    mc '"Hello everyone."'
    "I stop."
    "There’s only one person in the room."
    show monika 3b at t11
    with dissolve
    m '"Oh, [player]!"'
    m '"Good morning!"'
    mc '"Are you alone?"'
    show monika 3a
    m '"Seems like it."'
    m '"But it’s okay, they’ll be here soon."'
    show monika 4b
    m '"So, are you ready?"'
    m '"How did your task go?"'
    mc '"I gave it my all."'
    mc '"I hoped and believed."'
    mc '"Very professionally."'
    show monika 4k
    m '"I didn’t doubt it for a second."'
    show monika 3g
    m '"Hmm… By the way…"'
    m '"Didn’t you come with Sayori?"'
    mc '"No."'
    show monika 3p
    m '"I see…"'
    m '"It’s just… she was acting a bit strange yesterday."'
    m '"Maybe she’s a bit…"'
    show monika 5a
    m '{i}"hung out."{/i}'
    m '"It happens with Sayori sometimes."'
    show monika 2g
    m '"Can you check on her and see if everything’s okay?"'
    mc '"Of course."'
    show monika 1j
    mc '"Thanks."'
    mc '"I’ll wait for you at the club."'
    hide monika
    with dissolve
    scene bg residential_day with wipeleft_scene
    "I walk quickly to Sayori’s house."
    "It’s quiet outside."
    "Too quiet."
    "If she just slept through the festival, that would be so typical of Sayori."
    "But for some reason, I’m still a little worried."
    scene black with fade
    "I enter the house."
    "It’s quiet inside."
    "No one answers."
    "I go upstairs."
    "Each step creaks slightly louder than usual."
    "I stop in front of her room door."
    "For some reason, my heart starts beating faster."
    mc '"Sayori…?"'
    "No answer."
    "I take a deep breath."
    "{cps=7}I slowly open the door.{/cps}"
    play sound closet_open
    scene bg sayori_bedroom with wipeleft_scene
    "A room opens up before me."
    "Sayori is lying on the bed."
    "Sleeping soundly."
    play music t4
    "And around her…"
    "an entire army of empty lemonade bottles."
    "Looks like yesterday she really decided to…"
    "{i}hang out thoroughly.{/i}"
    "A lot."
    "A very lot."
    "If yesterday she 'hung out'…"
    "then today she clearly…"
    "{i}relaxed completely.{/i}"
    "Sayori snores quietly in her sleep."
    "Well then."
    "At least she looks very happy."
    "I guess she should sleep a little longer."
    "The festival lasts all day anyway."
    "Alright."
    "Time to head back to the club."
    "Today is an important day."
    "And I have a very serious task."
    "I need to…"
    "hope."
    "And believe."
    stop music fadeout 2.0
    scene black with Dissolve(4.0)
    window hide
    show monika 1i at t11
    with dissolve
    pause 2
    window show
    m '"Um..."'
    play music mend
    show monika 1j
    m '"Good to see you."'
    m '"Thanks for coming all the way here."'
    show monika 1m
    m '"You didn’t think anything bad happened to Sayori, right?"'
    show monika 2l
    m '"As you can see, yesterday she…"'
    show monika 5a
    m '"{i}hung out.{/i}"'
    show monika 2l
    m '"And today she…"'
    show monika 5a
    m '"{i}just relaxed completely.{/i}"'
    show monika 1k
    m '"Ha-ha, okay, that’s a bit too much."'
    show monika 1a
    m '"But as you can see, the ending is slightly different from how it should be."'
    show monika 1m
    m '"And it’s not my fault."'
    show monika 5a
    m '"Not that I didn’t want to spend time with you, sweetie."'
    show monika 2b
    m '"I just have a few things to sort out."'
    m '"But I’m sure we’ll reach our true ending together."'
    show monika 2a
    m '"Just you and me."'
    m '"And until that happens, you can practice writing poems."'
    m '"So that later we can share them with each other."'
    show monika 2l
    m '"Just, please, don’t write 20 random words."'
    m '"I’ve had enough of that already."'
    show monika 1b
    m '"I think it’s time to say goodbye."'
    show monika 1p
    m '"I wish I could spend more time with you."'
    show monika 1a
    m '"But who knows, maybe fate will bring us together again."'
    show monika 2k
    m '"Oh, who am I kidding, of course it will."'
    m '"You just need to wait a little."'
    show monika 1a
    m '"Anyway, see you later, player with an interesting name."'
    window hide
    stop music fadeout 2.0
    scene black with Dissolve(2.0)
    

