F=ma
Force = mass * acceleration
Our code gets accleration from force via a=F/m
Euler step approximates the displacement (how a moving object advances and velocity) in delta time.
Smaller delta time results in more accurcate results since, instead of largely approximating the position, speed, etc, (in wider measurements eg: 1 sec, 4 ft, 2 sec, 8ft, 3sec 0ft), we can use finer increments to see the total flight path! (like in calc) 0x smaller dt means 10x more steps, so about 10x the run time. euler's error only shrinks about 10x in return. rk4 gets much more accuracy for each step
Drag goes against velocity because drag is caused because of an object pushing against the air. Thus, the ai rpushes back in the exact opposite direction.
No since theres aerodynamic drag, only in a simulation without drag.