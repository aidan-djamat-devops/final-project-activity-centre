# Demo video script - Activity Centre Room Booking System

Length: about 7 minutes 20 seconds. Speaking time: Aidan about 2:30, Jason about 2:25, Jerrel about 2:25.

This script only shows features that work in the prototype. Changing, cancelling and the admin pages are
**talked about as next steps, not shown**, because they are not built yet.

## Before recording

- [ ] **Reset the sample data:** in the project folder, run `python database.py`. This deletes all other bookings.
- [ ] **Start the site:** run `python app.py` and leave that terminal open during the whole video.
- [ ] Set browser zoom to **110%** (Ctrl + plus), so the text is easy to read in the video.
- [ ] **Close all other tabs.** Then open exactly two tabs:
  - Tab 1: http://127.0.0.1:5000
  - Tab 2: http://127.0.0.1:5000/book (only used in the double-booking part)
- [ ] Turn off notifications. Open `bookings.py` in VS Code for the code part, scrolled to `check_booking`.
- [ ] Exact values to type:

| Part | Room | Date | Time | People | Name | Email |
|---|---|---|---|---|---|---|
| First booking (tab 1) | Tennis court | tomorrow | 14:00 - 15:00 | 2 | Aidan | aidan.demo@example.com |
| Double booking, tab 1 | Tennis court | tomorrow | 15:00 - 16:00 | 2 | Jason | jason.demo@example.com |
| Double booking, tab 2 | Tennis court | tomorrow | 15:00 - 16:00 | 3 | Jerrel | jerrel.demo@example.com |
| Too many people (tab 1) | Tennis court | tomorrow | 16:00 - 17:00 | **8** | Jason | jason.demo@example.com |

The booking code is random, so it will be different every time. Use the **Copy code** button, then paste it.
If something goes wrong, the sample code `AC-7K2P9` always works after a reset (tennis court, tomorrow 10:00).

## Script

| Time | Speaker | On screen | What to say |
|---|---|---|---|
| 0:00 - 0:25 | Aidan | Tab 1, home page. | "Hi, we are Aidan, Jason and Jerrel. This is our Web Programming project: the Activity Centre Room Booking System. It is a website where people can book a sports room in about one minute." |
| 0:25 - 0:55 | Jason | Stay on the home page. Point at the three boxes. | "The problem is simple. Today you often have to call or walk to the centre to book a room. Other booking apps make you create an account first. Many people just want to book one time, quickly, without a password." |
| 0:55 - 1:20 | Jerrel | Point at the two buttons, Book a room and Look up my booking. | "Our site has two types of users. Visitors book a room and get a booking code. Admins manage the bookings and the rooms. Today we show the visitor part. The admin part comes in the final version." |
| 1:20 - 1:45 | Jerrel | Click **Rooms** in the menu. Move the mouse over the four cards. | "Here are our four rooms: weightlifting, cardio, tennis and basketball. Each card shows the maximum number of people. The tennis court is for four people at most." |
| 1:45 - 2:35 | Aidan | Click **Book this room** on the Tennis court card. Show that Tennis court is already selected. Pick **tomorrow**, open the time list, choose **14:00 - 15:00**. Type **2**, name **Aidan**, email **aidan.demo@example.com**. | "I click Book this room, and the form opens with the tennis court already selected. I choose tomorrow. In the time list you can see one-hour slots from nine to nine. Some slots say taken, because someone already booked them. I pick two o'clock, two people, and my name and email. No account, no password." |
| 2:35 - 3:00 | Aidan | Click **Confirm booking**. Show the big code. Click **Copy code** ("Copied!" appears). Point at the yellow box. | "And done. This is my booking code. It's big, so it's easy to read, and with this button I can copy it. The yellow box reminds me to save the code, because there is no account. The code is the only way to find my booking." |
| 3:00 - 3:20 | Jason | Click **Book a room**. Choose Tennis court and tomorrow. Open the time list. | "Now let's try to break it. If I choose the tennis court tomorrow again, Aidan's two o'clock slot now says taken, and I can't select it. So the same slot can't be booked twice." |
| 3:20 - 4:00 | Jason | In tab 1 fill: tennis, tomorrow, **15:00**, 2, Jason, jason.demo@example.com. **Don't confirm yet.** Switch to tab 2, fill the same slot with Jerrel's values, click Confirm (code appears). Switch back to tab 1, click **Confirm booking**. Point at the red message at the top of the form. | "But what if two people fill in the form at the same time? I fill in three o'clock here, but I wait. In the second tab, Jerrel books the same slot first. Now I click confirm in my tab... and the website refuses it: the tennis court is already booked at that time. The server checks every rule again when you press confirm. My name and email are still filled in, so I only need to choose another time." |
| 4:00 - 4:25 | Jerrel | In tab 1 change the time to **16:00 - 17:00** and people to **8**. Click Confirm. Point at the red message. | "Next rule: too many people. The tennis court allows four. I type eight and confirm. The website says the tennis court allows at most four people. It also refuses zero people and times in the past." |
| 4:25 - 5:00 | Jerrel | In tab 1 click **Manage my booking**. Press **F5** to refresh the page. Paste Aidan's code (Ctrl + V; it is still copied from 2:35), click **Find booking**. | "Now I go to Manage my booking and refresh the page. The bookings are saved in a database on the server, so nothing is lost. I paste Aidan's code and click Find booking. Here is the booking: tennis court, tomorrow, two to three, two people." |
| 5:00 - 5:20 | Aidan | Stay on the booking details. | "In the final version, this page will also let visitors change the date, time or number of people, or cancel the booking themselves. They will only need this code." |
| 5:20 - 5:50 | Jason | Switch to VS Code, show `bookings.py`, scroll through `check_booking`. | "Here is how it works. The website is made with Flask, and the bookings are saved in an SQLite database. All booking rules are in one Python function, check_booking. The server runs it for every booking, so visitors can't skip the rules in their browser. The database also refuses two bookings for the same room and time." |
| 5:50 - 6:20 | Aidan | Back to the browser, home page. | "How is this different from Playtomic? On Playtomic you need an account before you can book. On our site you don't: you just get a code. And with that code, visitors will change or cancel the booking themselves, without calling the centre." |
| 6:20 - 6:45 | Jerrel | Stay on the home page. | "Of course, this is a prototype, so there are limits. The site only runs on our own computer for now. There are no emails yet, so you must save your code yourself. And the admin pages and login are not built yet." |
| 6:45 - 7:10 | Jason | Stay on the home page. | "Our next steps: put the website online, so everyone can use it. Add changing and cancelling for visitors. And build the admin pages with a login, so the staff can manage the bookings and rooms." |
| 7:10 - 7:20 | Jerrel | Home page. | "That's our project. Thank you for watching!" |
