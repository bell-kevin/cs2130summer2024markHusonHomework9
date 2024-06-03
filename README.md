<a name="readme-top"></a>

# Program - Functions: Identifying Properties

Due: Tue Jun 4, 2024 11:59pm

100 Possible Points

Submitted on Jun 3, 2024 11:20am

NEXT UP: Review Feedback

Attempt 1 Score:N/A

Unlimited Attempts Allowed

Given a function f from A={1, 2, 3, 4, 5} to itself, write a C, C++ or Java program to determine whether f is a valid function, one-to-one, onto, and/or a bijection.

Valid function: no x value has two y values and all x and y values are part of the 

                                   Domain and Range respectively (we will accept partial functions as valid)
                                   
One-to-one:  No y value has more than one x that maps to it  (e.g., f(3) = 2 and f(4) = 2 is

                                   NOT one-to-one)
                                   
Onto:  for every y in the Range, there is at least one x such that f(x) = y.

Bijection:  the function is both one-to-one and  onto

 Input should be entered through console prompts.  Here is a sample program for this part: functions.exe

Download functions.exe This is a command line program that can be run in Windows.   Your program MUST ask for the number of ordered pairs, then read each pair as one line of input.  Do NOT use strings for your input unless you use it only to perform error checking before converting the input values to integers.  If the values entered are not in the Domain or Range, keep reading in the ordered pairs, do not abort if a domain or range value is wrong.

Functions can be described as a set of ordered pairs. The program will be tested with the following sets of ordered pairs, written in F(x) = y form, though you should only accept    x    y    on each input line:

 Input #1:       Input #2:         Input #3:       Input #4:        Input #5:        Input #6:
  f(1) = 4          f(1) = 5             f(1) = 2          f(1) = 0            f(1) = 5          f(1) = 5
  f(2) = 5          f(6) = 4             f(2) = 4          f(5) = 4            f(2) = 4          f(2) = 4
  f(3) = 1                                   f(3) = 3                                  f(3) = 3          f(3) = 3
  f(5) = 2                                   f(4) = 2                                  f(4) = 2          f(2) = 2
                                                 f(5) = 1                                  f(5) = 1               
Your results should be
Valid              Not Valid            Valid             Not Valid         Valid              Not Valid
1-to-1                                     Not 1-to-1                            1-to-1
Not Onto                                Not Onto                              Onto        
Not Bijection                         Not Bijection                         Bijection

You do not need to check for one-to-one or onto if the entered values are not valid (i.e., check to see if in domain, range, then check to see if one value from the domain appears more than once).

Output results should be clearly displayed with appropriate labeling.  Two examples of such an output format are given here:

Function described by:
f(-3) = 5
f(6) = 4

This function is not a valid function.


Function described by:

f(1) = 1

f(2) = 4

f(3) = 3

f(4) = 1

f(5) = 1

This function is a valid function.

This function is not a one-to-one function.

This function is not onto.

This function is not a bijection.

Turn-in requirements:

Once you are satisfied with your program you should upload only the source code file to Canvas.

Function Properties		

Function Properties

Criteria	Ratings	Pts

Program II: Program compiles without errors
	
15 pts
Full Marks
12 pts
Program requires minor corrections to compile
up to 4 small, changes
6 pts
Program requires major modifications to compile
More than 4 corrections
0 pts
No Marks
	
/ 15 pts
Program II: Correct use of C/C++/Java statements
	
7 pts
Full Marks
5 pts
Program line lengths are excessive, reducing readability
0 pts
No Marks
	
/ 7 pts
Program II: Program logic clear and concise
	
15 pts
Full Marks
13 pts
Minor unnecessary or redundant statements, not affecting overall performans of program
8 pts
Overly complex or convoluted logic to impmlement the solution
0 pts
No Marks
	
/ 15 pts
Program II: Program appropriately commented
	
15 pts
Full Marks
8 pts
Program is missing required header comments, including name
0 pts
No Marks
	
/ 15 pts
Program II: Program executes according to specifications:
	
20 pts
Full Marks
18 pts
General functionality correct, with minor errors in program results
15 pts
Program input is poorly designed
0 pts
No Marks
	
/ 20 pts
Program II: Accommodates appropriate range of inputs:
	
5 pts
Full Marks
0 pts
No Marks
	
/ 5 pts
Program II: Outputs are formatted and easy to read:
	
5 pts
Full Marks
3 pts
Labels missing or spacing off
0 pts
No Marks
	
/ 5 pts
Program II: Test Function #1 - Correct Output
	
3 pts
Full Marks
0 pts
No Marks
	
/ 3 pts
Program II: Test Function #2 - Correct Output
	
3 pts
Full Marks
0 pts
No Marks
	
/ 3 pts
Program II: Test Function #3 - Correct Output
	
3 pts
Full Marks
0 pts
No Marks
	
/ 3 pts
Program II: Test Function #4 - Correct Output
	
3 pts
Full Marks
0 pts
No Marks
	
/ 3 pts
Program II: Test Function #5 - Correct Output
	
3 pts
Full Marks
0 pts
No Marks
	
/ 3 pts
Program II: Test Function #6 - Correct Output
	
3 pts
Full Marks
0 pts
No Marks
	
/ 3 pts
Total Points: 0

Example

![p](https://github.com/bell-kevin/cs2130summer2024markHusonHomework9/blob/main/given/cs2130.PNG)

My output

![p](https://github.com/bell-kevin/cs2130summer2024markHusonHomework9/blob/main/mine/done.PNG)

--------------------------------------------------------------------------------------------------------------------------
== We're Using GitHub Under Protest ==

This project is currently hosted on GitHub.  This is not ideal; GitHub is a
proprietary, trade-secret system that is not Free and Open Souce Software
(FOSS).  We are deeply concerned about using a proprietary system like GitHub
to develop our FOSS project. I have a [website](https://bellKevin.me) where the
project contributors are actively discussing how we can move away from GitHub
in the long term.  We urge you to read about the [Give up GitHub](https://GiveUpGitHub.org) campaign 
from [the Software Freedom Conservancy](https://sfconservancy.org) to understand some of the reasons why GitHub is not 
a good place to host FOSS projects.

If you are a contributor who personally has already quit using GitHub, please
email me at **bellKevin@pm.me** for how to send us contributions without
using GitHub directly.

Any use of this project's code by GitHub Copilot, past or present, is done
without our permission.  We do not consent to GitHub's use of this project's
code in Copilot.

![Logo of the GiveUpGitHub campaign](https://sfconservancy.org/img/GiveUpGitHub.png)

<p align="right">(<a href="#readme-top">back to top</a>)</p>
