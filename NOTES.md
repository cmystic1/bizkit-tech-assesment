#Rental Days Bug
to_date - from_date is correct but lacks + 1 
if to date is 12 and from_date is 10 
that would be 10, 11, 12 so 3 days
but to_date(12) - from_date(10) only returns 2 that is why we need + 1
to keep the actual days so to_date - from_date + 1 = result(3)

#Show the failure
Existing booking: Jan 10–15. A new booking for Jan 5–12 was wrongly allowed by the original code

#AI use
I did use chatgpt for explaining the code to me since I am a beginner in python to be honest jsut learned it then switch to claude to get more explaination step by step to further explain the code. I would have use claude to finish in secs but I love to learn python since I am learning this specific language at the moment so I made it explain to me instead of make it code. that's all 

#notes
I have left comments on every changes I made so it is easy to trace for you guys
I  have also added test.py for testing.