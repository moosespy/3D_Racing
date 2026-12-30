<img width="466" height="234" alt="Screenshot 2026-12-13 11 20 16 AM" src="https://github.com/user-attachments/assets/fea35255-11bc-4401-8c43-b4ccd7d36f03" />
<img width="582" height="293" alt="Screenshot 2026-12-13 3 27 01 PM" src="https://github.com/user-attachments/assets/44be52a6-a503-4dfc-95c7-221cb8bd0116" />
<img width="581" height="291" alt="Screenshot 2026-12-13 3 25 41 PM" src="https://github.com/user-attachments/assets/b0075a3d-aed0-4d30-b398-79ab6497cbc1" />

Note: Pictures may be outdated

# 3D_Racing
This is a 3D game made in pygame, where the goal is to set the fastest possible lap times that you can! 

## Gameplay
### Movement
Player 1 uses wasd to move around, with 'w' being acceleration, 's' being braking/reverse, and 'a' and 'd' turning the player.

Player 2 uses the arrow keys to move in similar fashion to player 1.

### Car Setup
An integral part to the game, car setup allows the players to adjust the setup of the aerodynamics, brakes, tires, and gear ratios. This is an important part of the game, as some tracks vary heavily in the car requirements to go at a high speed.

Aerodynamics is a setting from 1 to 5, and adjusting it changes the overall drag and downforce of the car. Higher settings mean high downforce, which means faster and grippier cornering, and high drag, meaning a slower car on straight lines. Lower settings mean low downforce, which means that the corners are less grippy, but also low drag, meaning driving on the straights is extremely fast.

Brakes are a setting from 1 to 5, and adjusting it changes the intensity of the braking and entry into the corner. Higher settings mean that you brake harder and faster, allowing late braking, but the rear slides more, resulting in a more slippery entry into the corner. Lower settings mean that you brake smoother and gentler, but that means you can't brake as late and you have to brake earlier, although you can flow easier into the corners.

Tires are a setting from 1 to 3, and adjusting it changes the grip levels of the tires. Higher settings result in higher grip in general, which is usually preferred as it is quite stable. However, lower settings result in a car that can drift around corners, which can be fun to play with, but additionally, if you are skilled at drifting, you can carry more speed out of the corners, resulting in faster corner exits.

Gears are a setting from 1 to 3, and adjusting it changes the gear ratios of the car, which changes acceleration vs top speed. Higher settings result in a high top speed, which is very useful in straights, but also results in lower acceleration, meaning that exiting slow corners and starting the lap can be much slower. Lower settings result in rapid acceleration but a lower top speed, meaning you can get up to a fast speed quicker but cannot exceed certain speeds on straights, which is useful in lower-speed tracks with many corners.

### Damage
Colliding with a wall gives you damage based on how high your speed was while colliding with that wall - it doesn't matter what angle you hit it at, it's purely based off how fast you were going.

Damage to your car results in your lateral speed increasing, to attempt to reflect how it is harder to control your car while it is damaged.

Over 100 damage to your car means that you cannot continue and must restart the entire program to try again. The other player, however, can keep playing until they quit or accumulate 100 damage themselves.

### Timing
The start/finish line of a lap is the line of white blocks on the ground. Once you aren't touching this line anymore, your time starts, and will keep running until you cross the start/finish line again.

If your time is faster than your previous best, it's logged as your best time.

### Tracks
There are three tracks, each with different characteristics. 

The first one is like a test track - it's just a small oval, and can be completed in under 10 seconds with the right setup.

The second one has many hairpins and chicanes, and is a track that generally requires lots of downforce and doesn't rely on as much straight-line speed, although there is a long straight.

The third one is a very high-speed track that doesn't have many corners that require sharp braking except for one hairpin in the middle, and generally this track would benefit from a fast setup without much cornering requirements.

The tracks are chosen at the start of the game, in the menu screen.

## Raycasting
### How it works
A raycaster converts 2d maps into 3d visuals. The raycaster will look at a map, which is a list of lists like this: 
raycaster looks at a map, which is a list of lists like this:

[1, 2, 1, 2, 1, 2, 1, 2, 1],

[2, 3, 0, 0, 0, 0, 0, 3, 1],

[1, 3, 0, 0, 2, 1, 0, 0, 1],

[2, 1, 2, 0, 0, 2, 0, 0, 1],

[1, 2, 0, 0, 1, 1, 4, 4, 1],

[2, 0, 0, 0, 0, 0, 0, 0, 1],

[1, 1, 1, 1, 1, 1, 1, 1, 1]

This map is converted into a coordinate list, with each number being a chunk of the map. For example, in this map (1.5, 1.5) would be in the exact middle of the topleft 3, and (6.5, 4.5) would be the leftmost 4.

Once you have a coordinate list, the player's x and y is set somewhere in this map. Essentially, they are a single dot facing a certain angle. Fron this dot, a number of rays (120 in my game) are sent out evenly spaced across a 60 degree field of view, moving forward pixel by pixel using a for loop, until the ray hits something that the code wants it to show. 

### Drawing Walls and Floors
In my code, 1s and 2s are different-colored walls, 3s are gravel, and 4s are the start/finish line. If the ray hits a section of the map marked, say, 1, it checks how far it has went (how many times the for loop has repeated) and draws a vertical line relative to the distance it went, to simulate depth effectively - the farther it went, the shorter the line.

The shading of the walls also depends on how far the ray went - the farther away, the darker it is, acting as another way to simulate depth.

### Sprite Drawing
There's not much of sprite drawing, but the other players are represented as 2d circles in this game. The other players have one coordinate point, and a vertical circle is drawn around that point in the screen, similar to how walls are drawn.

### Collision
Wall collision checks the distance between the player's coordinates and the wall coordinates. It checks both if you are currently colliding with a wall and if moving will collide you into a wall.

### Splitscreen
As this is a two-player game, there are two raycasters running at the same time, each blitting onto two seperate surfaces.

## Car Movement
### Directional Vectors / Grid Position
Car movement checks what angle you are heading at and your current speed. Using trigonometry, you can calculate that going at a certain speed at a certain angle gives you delta coordinates, (dx, dy), or (cos(angle) * speed, sin(angle) * speed). You can also check which chunk you are in, based on your coordinates, and the next chunk that you will hit based on your trajectory.

Since car movement is not purely based on forward movement, however, there must also be a lateral movement check. The initial x-lateral movement would be -dy, and the y-lateral movement would be dx, to give a perfect 90 degree clockwise forward vector check. This is crucial for separating forward momentum from sideways drifting.

Using a dot product of the vectors, you can calculate how fast the car is actually moving in the direction it is facing.

### Surface Grip, Acceleration, Braking
If the car is on chunk 3 (gravel), the grip is halved, which reduces the turning ability and increases the lateral movement, creating a sliding effect.

Accelerating adds forward force to the car's velocity, which is scaled by the car's acceleration statistics and the surface grip that it is currently on (gravel is harder to accelerate on).

If the car is still moving forward at all, then pressing the 'down' key means that it brakes a certain amount, scaled by the braking stat. However, once the car stops entirely or is moving really slowly, holding down puts the car into reverse.

### Steering
Steering is interesting, in that if you move backwards, steering will still turn the front wheels the same way, meaning that the angle you turn towards is the opposite of the angle you'd turn towards if you were going forwards. Consequently, using the dot product to check which direction you are going, steering changes the angle you face based on your turning statistic and the way that you're going.

Also, you can't turn when you aren't moving. You have to be moving in some direction.

### Drifting & Friction
The total velocity of the car is forward speed and lateral speed combined. When on normal road (chunk 0), lateral speed is determined by your tires stats. On chunk 3, you slide quite a bit more, though, since there's less grip.

There is also rolling resistance, which is also impacted by the tires. Grippier tires will slow down faster naturally when coasting, and smoother tires keep their speed better when coasting. Either way though, the friction of the car will slow the car down, by multiplying the forward speed by a coefficient.

## UPDATE: New Features For Week 10 of Terra
### Sprite Rendering
The players are rendered as actual cars now, which looks a lot better overall. Player 1 is orange, and player 2 is blue. The automated opponents (see below) are also shown as green versions of the same cars.

### Camera Angles
Each player has three camera angles: 1st person, 3rd person behind car (looking forward), 3rd person in front of car (looking backwards). Also, this means raycasting is done from the camera position, not the player position.

### Checkpoints
There are checkpoints placed around the track, to ensure that the players hit all checkpoints before crossing the finish line, to prevent players not actually going around the whole track and still setting a time. 

### Automated Opponent
The automated opponents are essentially players coded to go towards the next checkpoint it has not hit yet. They are green in color, and there are 8 of them. Each turns at the same rate as the players, accelerates at the same rate, and also brakes at the same rate. However, they do not take damage, and are always consistent as of now (not necessarily consistently fast).

The movement rules coded into the bot are: 
1. If angle to next checkpoint is not equal to current angle, turn towards checkpoint
2. Brake if going at 'x' speed, and either be more than 'y' degrees off from the next checkpoint or be within 'z' blocks from the next checkpoint and the checkpoint after that is more than a 'w' degree turn
3. If you don't brake, accelerate

The braking rule has different values of 'w', 'x', 'y', and 'z' for each bot - none are exactly the same. Acceptable values for a bot would be w = 40, x = 2, y = 35, z = 4.5

### Leaderboard
There is a leaderboard tracking the best times between the players and automated opponents, and it automatically updates itself to put the fastest times at the top.

### Current Car Setup Text
Really just a 'this is the current setting of the part of the car' so you know to reduce or increase, minor fix but really useful!

### Sessions
There are now sessions - practice, quali, and race. As of now, they don't do anything in particular (except for quali, which has a 3-minute timer until the session is completely ended)

### Pause Feature
There is a pause feature, pausing all opponent and player movement as well as the stopwatches and timers.

### General Bug Fixes
From the previous version, not all setup was linked to the right variables - apparently changing tires settings actually adjusted the brakes setting, accidentally. Also, the sprite rendering was rendering differently than raycast, resulting in cars appearing through walls and going through them.

## Closing Notes
This was made with pygame, and is my 2nd 3D game, and my 7th pygame game ever. I hope you enjoy playing it!

To run it, go to the demo link: https://github.com/moosespy/3D_Racing/releases/tag/v1.0.0, and run the executable.

No extra extensions or modules other than pygame, sys, math, and random were used in the creation of this game.
