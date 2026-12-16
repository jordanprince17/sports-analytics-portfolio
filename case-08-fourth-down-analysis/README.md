Analytical Package README
Case
Rewriting coaching fourth down chart to benefit the team on fourth downs. 
Files in this folder

README — covers the files in the folder and what each does, how to reproduce the analysis, and an AI-use section
Case 8 — provided by the instructor, unmodified
Fourth_Down_Coaching_Chart — Modified chart showing the new coaching recommendations for 4th down
legacy_fourth_down_chart — provided by the instructor, unmodified
Week8_fourth_down_pbp — provided by the instructor, unmodified
Modified_Week8_fourth_down_pbp — workbook that produced the analysis, modified
Week8_pbp_data_dictionary—  provided by the instructor, unmodified
How to reproduce
Google Docs + Google Sheets
The analysis uses the original Excel play-by-play workbook containing 155,579 NFL plays from the 2022–2025 regular seasons and postseason. We identified fourth-down run/pass attempts as GO, field-goal attempts as FG, and punt attempts as PUNT. We compared the average win probability added (WPA) for each action within field-position and distance groups. For the new chart, an action needed at least 25 observations in a cell to be eligible for recommendation; where no action met that minimum, PUNT was used as a conservative fallback.
The complete source contains 16,301 fourth-down plays, of which 16,287 were classifiable as GO (3,349), FG (4,131), or PUNT (8,807). Fourteen fourth-down QB kneels were not treated as a decision among the three actions.
Data sources
One line per dataset used. Include original source, date accessed, and what you did to it.
Week8_fourth_down_pbp — provided by the instructor, unmodified
AI use
ChatGPT assisted in double checking the calculations done after they had been completed and understanding the numbers that were put out by the simulation. Other AI tools are built into google docs and were not utilized other than grammar and spellcheck in the all documents.

Collaboration
N/A
