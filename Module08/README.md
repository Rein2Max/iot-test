# Team Formation
> Our final project's name is Katzenfutterautomat - it's an automated cat feeder that fills in the bowl remotely to the required mass. 
> Important components are: motor, weights, camera, as well as the implementation of everything learned throughout all of the modules.

## Architecture and Integration

# Design 
>The composition consists of the body, to which we attach the motor (the spinning wheel), the entrance filler located at the top of body, the exit that looks like a slide, where the food descends onto the bowl that stands on the weighs that calculates the total weight. At the top there is also a camera displaying the environment around the bowl

> In NodeRED dashboard there is a camera, graphical representation of activity, weights status, motor controls alongside the wiggle algorithm and the camera 

## My Part of the Project
> My focus lied on building the motor for our team - it is a core component of our project and if it doesn't work, the whole idea becomes pointless.
> The motor spins the wheel to the certain point until the total weight is satisfactory. The user can also control the motor to his heart's content. There is also a wiggle algorithm where the wheel needs to spin back and fourth in order to rid itself off the stuck cat food in the system (although that is purely a designer's fault)
> The Motor works via the Arduino board connected to Atom S3 that works via Micropython program where we ran multiple tests, examining the motor and its limits.

> The project was a success: there are still a lot to be improved, but the overall idea was implemented, the problem lies mainly in the hardware limitations

## Presentation and Delivery

> Each one of us took 5 minutes in order to explain what our whole project is about. 

- Maksym Sukhonosov: Motor
- Kelvin Franke: Camera
- Julius Zuenkeler: NodeRed Live Demo
- Robin Timmerman: Design
- Martin Schmidt: Weights
- Shuofeng Liu: NodeRed System Architecture

Link to the final project where everything is detailed thoroughly can be found [here](https://github.com/martin11110365-hub/katzenfutter-automat)