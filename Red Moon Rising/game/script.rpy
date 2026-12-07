# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define uk = Character("???", who_color = "#a83232")
define sm = Character("Scarlet Mask", who_color = "#a83232")
define narrator = Character(what_italic=True)
define wk = Character("White Knight", who_color = "#FFFFFF")


transform rightside:
    zoom 0.25
    xalign 0.8
    yalign 1.0

transform leftside:
    zoom 0.25
    xalign 0.2
    yalign 1.0

transform centerside:
    zoom 0.25
    xalign 0.5
    yalign 1.0

# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg computer

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.


    # These display lines of dialogue.

    narrator "It's been nearly a month since this all began."

    narrator "You, White Knight, have been investigating the disappearance of The Architects, the city's greatest
    team of heroes. In doing so, you discovered a conspiracy leading all the way up to the highest levels of
    government in the city."

    narrator "Government officials have been involved with a group known as the Red Masks, a criminal organization
    who seem to have their fingers in every kind of illegal activity in the city. As a lone teen hero, you were
    in over your head trying to deal with all of this."

    narrator "You've finally tracked down the leader of the organization, known only as Scarlet Mask, to this
    underground facility deep in the heart of the city."

    show sm at rightside
    
    narrator "After fighting your way through dozens of mooks, you finally come to what looks to be an audience
    chamber. Well, throne room would be more accurate, as on the dais in front of the huge array of computers
    there's a throne. Lounging on it is a girl your age."

    narrator "She's dressed much like the henchmen you've seen so far- red leather jacket, black tech pants,
    and red animal mask, although hers looks slightly different. Instead of being a full animal, it's instead
    shaped like the jaw bones of some predatory beast."

    narrator "As you enter she claps slowly."

    uk "Congratulations, hero. You've finally made it."

    hide sm
    show wk at leftside

    wk "Who are you?"

    hide wk
    show sm at rightside
   
    uk "Me? Why, isn't it obvious? I'm Scarlet Mask."

    hide sm
    show wk at leftside

    wk "You? But... you're just a teenager."

    hide wk
    show sm at rightside

    sm "And? So are you."

    menu:
        "...Fair point. But how did you get so many city officials involved?":
            jump fairPoint
        "That's not the point. What have you done with the Architects?":
            jump notThePoint
   
    label fairPoint:

        sm "Simple. I offered them something they already wanted."

        hide sm
        show wk at leftside

        wk "What do you mean?"

        hide wk
        show sm at rightside

        sm "All the city officials involved in the Red Masks were already corrupt. I just offered them the
        chance to line their pockets some more."

        hide sm
        show wk at leftside

        wk "How could you possibly know that all of them were already corrupt?"

        hide wk
        show sm at rightside

        sm "Because I'm psychic."

        narrator "She smiles, tapping her temple."

        sm "I read their minds and saw the things they'd already done. Then I offered them more, and the greedy
        things snatched up the opportunity."

        menu:
            "What, your organization is just to help corrupt officials get richer?":
                sm "What an accusation. No, I'll tell you what it's for."
                jump theWhy
            "If you're really psychic, what am I thinking right now?":
                jump proveIt

        

    label notThePoint:

        sm "Don't worry. They're quite safe. They're asleep in the holding cells here."

        hide sm
        show wk at leftside

        wk "How did you capture them, anyway? They're the most powerful heroes in the city."

        hide wk
        show sm at rightside

        sm "For a team of capable heroes, they don't have very good psychic defenses. I used an amplifier on
        my psychic powers to induce sleep so they couldn't get in my way."

        menu:
            "You monster, I'll put a stop to you!":
                
                $ destroyEvidenceFlag = False 

                narrator "As you lunge toward her, she leaps from her throne and blocks your first blow."

                jump startTheFight
            
            "Get in the way of what?":
                
                sm "I'm glad you asked."
                
                jump theWhy
    
    label proveIt:
        
        sm "You were just considering whether to ask me if the Red Masks are just around to help corrupt
        officials get richer."
        
        menu:
            "Okay, you're psychic. So... is it?":
                
                sm "What an accusation. No, I'll tell you what it's for."
                
                jump theWhy
            
            "So you invade people's minds. That's all the proof I need that you're evil.":
                
                $ destroyEvidenceFlag = False
                
                narrator "As you lunge toward her, she leaps from her throne and blocks your first blow."
                
                jump startTheFight

    label theWhy:
        
        narrator "Scarlet Mask stands up from her chair, casually walking over to the huge computer behind the
        throne. Now that she's drawn your attention to it, you can see it's processing some kind of data. A
        loading bar takes up most of the main monitor."

        sm "I'm technically a criminal mastermind, but it was all for a reason. These corrupt officials have
        destroyed so many lives. They put their own interests above the needs of those they're meant to serve."

        sm "So I thought, as someone who can actually tell when someone's lying, I could put my powers to good
        use. Being psychic is all well and good, but it doesn't hold up in the court of law. I needed evidence."

        sm "I approached these officials as the messenger of a mysterious criminal mastermind, Scarlet Mask. I
        told them there was an opportunity for them to profit, and without fail every single one joined me. The
        more they did the better, because I was watching all of them and recording every illegal activity."

        narrator "She gestures to the other monitors, showing all kinds of shady dealings. A judge taking a
        bribe here, the mayor spending government funds on himself there, all of them flashing across the
        screens fast enough to make anyone dizzy."

        sm "And now? Now I can send all this evidence out to every news organization and every upstanding official
        left in the city. Finally, I can make these people face consequences for their actions."

        narrator "She turns to you again, smiling as the loading bar behind her creeps along."

        sm "The Architects tried to stop me before this was ready. But as soon as it's out there, I'll release them.
        You though, you understand what it's like to be looked down on by adults."

        narrator "Before you can protest at her invading your mind, she puts a hand up to stop you."

        sm "I don't have to read your mind to know that. I've been where you are: trying to do the right thing,
        only to have the people you look up to dismiss you. After all, why aren't you a part of the Architects?
        You're just as accomplished as any of them."

        sm "If you let me go, I can promise you the Red Masks will go away as well. After all, I collected
        enough evidence that they should all go to jail for a long, long time."

        menu:
            "Why should I believe you?":
                jump believeYou
            "Even if I do, how are you going to avoid getting caught by the Architects?":
                jump howNoArchitects

    label believeYou:
        sm "You can take a look at the evidence yourself if you like."

        narrator "She steps to the side, gesturing for you to come up to the computer. You approach, seeing the
        evidence flash across the screens."

        menu:
            "{i}Destroy the evidence{/i}":
                
                $ destroyEvidenceFlag = True
                
                narrator "With this opportunity, you quickly type on the computer before Scarlet Mask can stop
                you, deleting the evidence before it has a chance to finish uploading. You bring your fist down,
                your super strength destroying the computer for good measure."

                sm "You really shouldn't have done that."

                narrator "She lunges at you and you barely have time to block her first attack."

                jump startTheFight
            
            "Seems like you've got this pretty well handled. What do you need me to do?":

                narrator "She smiles, clearly relieved."

                sm "Once this has finished uploading, I'll wake up the Architects. While I'm making my escape, I'll
                need you to distract them."

                hide sm
                show wk at leftside

                wk "I'll do my best"

                hide wk
                show sm at rightside

                narrator "She holds out her hand to you."

                sm "Thank you. I'm glad my trust in you wasn't misplaced."

                narrator "You take her hand, shaking it."

                hide sm
                show wk at leftside

                wk "You're doing the right thing. It's the least I can do to help you."

                hide wk
                show sm at rightside

                narrator "As you speak, the loading bar finishes its journey across the screen. Scarlet Mask goes to
                the side of the room where there's some sort of elevator waiting to take her up to the surface."

                narrator "As she climbs inside, she gives you one final wave, disappearing right as the Architects
                burst into the room."

                jump helpEpilogue
        
    label howNoArchitects:
        sm "That's where you come in. I need you to distract them while I make my escape."
        menu:
            "Okay, I'll help you":

                sm "Thank you. I'm glad my trust in you wasn't misplaced."

                narrator "She holds out her hand to you. When you take it, she shakes it."

                narrator "As you speak, the loading bar finishes its journey across the screen. Scarlet Mask goes to
                the side of the room where there's some sort of elevator waiting to take her up to the surface."

                narrator "As she climbs inside, she gives you one final wave, disappearing right as the Architects
                burst into the room."

                jump helpEpilogue

            "You're delusional if you think I'm going to help you escape the consequences":

                $ destroyEvidenceFlag = False

                narrator "She sighs."

                sm "I can at least say I tried."

                narrator "She lunges toward you and you barely have time to block her first blow."

                jump startTheFight

    label helpEpilogue:
        
        hide sm
        
        narrator "Thanks to you, Scarlet Mask is never found. The other members of the Red Masks are almost all
        apprehended, and those who scatter to the wind will never be able to come back to the city."

        narrator "The corrupt officials are prosecuted for their crimes thanks to the overwhelming evidence
        collected on them. The Architects, while unhappy that Scarlet Mask made her escape, do their due diligence in
        overseeing justice carried out."

        narrator "Some see Scarlet Mask as a criminal mastermind through and through, still calling for the Architects
        to find her and bring her to justice. There are some, though, who see her as a hero for what she's done. You
        count yourself among them."

        narrator "{size=+10}{b}The End{/b}{/size}"

        return

    label startTheFight:
        narrator "After the block, Scarlet Mask jumps away. You go to close the distance, going for a punch which she
        sidesteps, letting your momentum carry you forward and out of reach of her. This continues for a few moments,
        you doing your best to land a blow and her dodging."

        narrator "You can tell something from this exchange: It doesn't seem like Scarlet Mask has any physical
        powers. She's certainly skilled at some kind of martial art because she's holding her own, but she lacks the
        brute strength you have."

        narrator "You decide to change tactics. If she's not going to let you get close enough to land a hit, you'll have
        to do something else."

        if destroyEvidenceFlag:
            menu:
                "{i}Use your belt as a whip{/i}":

                    jump whip

                
                "{i}Wait for an opening in her defenses{/i}":

                    jump wait


        else:
            narrator "You know you have to destroy the evidence if you're going to stop her. The question is whether
            or not you can close the distance before she can stop you."
            menu:
                "{i}Rush the console{/i}":

                    jump rushConsole


                "{i}Break the throne and throw it at the console{/i}":

                    jump throwThrone

    label rushConsole:

        $ destroyEvidenceFlag = True

        narrator "You don't think about what you're about to do. Instead, as you run towards Scarlet Mask she dodges
        once again and you take the opportunity to slam full force into the computer."

        narrator "With a shrieking of metal, the computer buckles under the force of your assault and sparks shoot
        from the console as all the screens turn black."

        narrator "As you turn to face Scarlet Mask again you suddenly feel her leg wrap around yours, pulling back
        and taking your feet out from under you. With your superhuman durability you don't take any damage as your
        head hits the console on the way down, but it's still jarring."

        narrator "You can feel her wrench your arms back behind you, putting you in a difficult position."

        narrator "Or it would be, anyway, if you weren't much stronger than her."

        narrator "After getting your bearings, you tear your arms free of her grasp, putting your hands on the ground
        and pushing yourself back to your feet. As soon as your hands are free you feel Scarlet Mask leap away from you."

        narrator "When you turn to face her again you can see the clear frustration written on her face."

        sm "Do you have any idea what you've just done? That was years of work you just destroyed."

        hide sm
        show wk at leftside

        wk "You're a villain and I'm a hero. It's my job to stop you."

        hide wk
        show sm at rightside

        narrator "She sneers at you."

        sm "You're a fool if you think the world is that black and white. But what else should I have expected from
        someone who calls themself White Knight?"

        narrator "You don't wait for her to insult you more. You go in for another head on attack which she once again
        dodges. Feeling frustrated yourself, you know you can't beat her this way. To capture her, you're going to
        have to change tactics."

        menu:
            "{i}Use your belt as a whip{/i}":
                jump whip

            "{i}Wait for an opening in her defenses{/i}":
                jump wait

    label throwThrone:
        $ destroyEvidenceFlag = False

        narrator "You back up until you can feel the dais behind your feet. You turn and rush up to the top of it,
        grabbing the throne and pulling until you rip it free of its base."

        narrator "You're about to turn and throw it toward the console when you feel a hand around your ankle that
        yanks you off balance. You fall to the ground, the throne in your hands crashing to the floor below where
        it shatters into pieces far too small to destroy the console."

        narrator "You turn to see Scarlet Mask letting go of your foot, pulling herself back into a defensive stance.
        Knowing she's a psychic, you're sure she knows your plan to destroy the console which means you won't have
        time to try and outsmart her before the files upload."

        narrator "You suppose you'll have to settle for taking her into custody instead. But how will you catch her
        when she dodges your every attack?"
        
        menu:
            "{i}Use your belt as a whip{/i}":
                jump whip

            "{i}Wait for an opening in her defenses{/i}":
                jump wait

    label whip:
        
        narrator "You pull off your belt, holding it near the buckle. Without thinking more about it, you start to
        whip it towards her. She seems less able to predict where the belt will go compared to where you are, and
        you manage to hit her a couple of times before she can dodge out of the way."

        narrator "This time, you telegraph where the hit is going to land, and she raises an arm to block it..."

        narrator "Which is exactly what you wanted. The belt wraps around her arm, and before she can do anything
        to get out of it, you yank her towards you. She falls to the ground in front of you, and you grab
        her other arm before she can pull herself free."

        hide sm

        if destroyEvidenceFlag:

            narrator "With Scarlet Mask in your grasp and her plot foiled, you call in the local law enforcement to
            your location. All the Red Masks in the facility who don't manage to escape are taken into custody along
            with their leader."

            narrator "With Scarlet Mask safely in the hands of the police, you go looking through the facility and
            find the Architects, waking them from their psychic slumber. You fill them in on all that happened and
            they commend you for your heroic deeds."

            narrator "With the evidence destroyed, you don't manage to catch the corrupt officials of the city at this
            time. But with the knowledge that they're out there, you know you'll find them and be able to bring them
            to justice."

            narrator "No one but you and the Architects will ever know Scarlet Mask's true goal in all of this but
            in your heart you believe that no criminal should be able to escape the consequences of their actions.
            You're proud to say that in the end Scarlet Mask didn't."

            narrator "{size=+10}{b}The End{/b}{/size}"

            return
        
        else:

            narrator "With Scarlet Mask in your grasp, you call in the local law enforcement to your location. All
            the Red Masks in the facility who don't manage to escape are taken into custody along with their leader."

            narrator "With Scarlet Mask sasfely in the hands of the police, you go looking through the facility and
            find the Architects, waking them from their psychic slumber. You fill them in on all that happened and
            they commend you for your heroic deeds."

            narrator "With the evidence released to the world, there are mass arrests of corrupt city officials.
            You're sad to say that many people view Scarlet Mask as a hero because of the good that she did in spite
            of the methods she took to get there."

            narrator "In your heart you believe that no criminal should be able to escape the consequences of their
            actions. You're proud to say that Scarlet Mask didn't, but it makes you a controversial figure in the eyes
            of the citizens. You think you can live with that."

            narrator "{size=+10}{b}The End{/b}{/size}"

            return

    label wait:

        narrator "You decide to keep fighting, but look for a misstep on Scarlet Mask's part to take advantage of."

        narrator "You go in for a strike, which she dodges. This time you watch her closely. You see that she slightly
        falters when stepping with her left foot. The two of you stand apart from each other once again."

        narrator "For your next attack, you feint another strike with your fist, but go to sweep her left leg at the
        last second."

        narrator "Too late you realize that she was waiting for you to do just such a thing. The opening was a trap
        laid for you. She jumps into the air and you slip, falling prone."

        narrator "Still, she doesn't slow down. She leaps back toward a platform by the wall, pulling a lever there. As
        she does the floor electrifies and you feel your muscles seize as the shock goes through you."

        narrator "You can't tell how long this goes on for, but when the current subsides you don't see her anywhere in
        the room. A few seconds after you come to, the Architects burst in and you realize that Scarlet Mask has escaped."

        hide sm

        if destroyEvidenceFlag:
            narrator "You tell the Architects all that happened, including the fact that you managed to stop Scarlet
            Mask's plot before it could come to fruition. They commend you for your efforts and go to find the
            criminal mastermind themselves."

            narrator "No one ever sees Scarlet Mask again. You manage to capture some of the Red Masks who couldn't
            escape from the facility in time, but finding the rest of the syndicate proves to be much more difficult."

            narrator "With the evidence destroyed, you don't manage to catch the corrupt officials of the city at this
            time. But with the knowledge that they're out there, you know you'll find them and be able to bring them
            to justice."

            narrator "No one but you and the Architects will ever know Scarlet Mask's true goal in all of this. You
            wish you could have brought her to justice, but you'll have to satisfy yourself with stopping her from
            releasing the evidence."

            narrator "{size=+10}{b}The End{/b}{/size}"

            return

        else:
            narrator "You tell the Architects all that happened. You can tell they're disappointed when they say you
            tried your best before going to find the criminal mastermind themselves."

            narrator "No one ever sees Scarlet Mask again. You manage to capture some of the Red Masks who couldn't
            escape from the facility in time, but finding the rest of the syndicate proves to be much more difficult."

            narrator "With the evidence released to the world, there are mass arrests of corrupt city officials.
            You're sad to say that many people view Scarlet Mask as a hero because of the good that she did in spite
            of the methods she took to get there."

            narrator "You regret letting Scarlet Mask slip through your fingers, but not everyone sees it as a tragedy.
            Many people of the city see her as a hero for what she did for the city. You vow to yourself that, no matter
            what it makes the people think of you, you'll find her one day and bring her to justice."

            narrator "{size=+10}{b}The End{/b}{/size}"

            return
        

    # This ends the game.

    return
