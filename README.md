Risky Business is a game that's totally not about gambling… but rather about risking digital "cash" to
win or lose based on random chance. The program starts with a welcome and a main menu with the
following options:
• (P)lay
o Pressing P (or p) plays a turn of the game where you can choose an amount to risk up to
your current balance. You can then choose from 3 risk-reward levels, as shown in the
sample output below. Notice the error checking looping on both the risk amount and the
risk option. Notice also that we have explicitly taught how to handle errors like this using
the error checking pattern: https://github.com/CP1404/Starter/wiki/Programming-
Patterns#error-checking
You may also remember that we have written useful functions for getting valid inputs
before, e.g., https://github.com/CP1401/Practicals/tree/master/prac_06#example
So… follow what you've been taught and feel confident that you're on the right track! ☺
• (I)nstructions
o This prints the instructions for the program. Notice that the instructions reference values
like the percentages for chance and reward, and remember that we've taught you about
using CONSTANTS in places where values appear more than once – like in print
statements and in calculations.
• (D)isplay report
o This displays a report of all the results from the game so far, unless there are no results
yet. Use a list to store the results of each turn. Notice how the dollar values are formatted
and line up neatly. Only store each result in the list. Do not store anything else like the
balance, just the result.
• (S)how statistics
o This displays statistics about the turns as in the sample output: minimum, maximum, and
win/loss percentages, unless there are no results yet.
• (Q)uit
o Choosing this option will end the main menu and then display the report again. Notice that
you have been taught how to write menus and you know that (Q) should not be a separate
option within the menu, but rather the quit condition with final actions coded outside the
main menu loop: https://github.com/CP1404/Starter/wiki/Programming-Patterns#menus
o When the user quits, they are presented with a summary including the standard report.
They are then offered the choice of saving their results to the file results.txt. If they don’t
say no, the values in the results list are written to the file, one value per line.
