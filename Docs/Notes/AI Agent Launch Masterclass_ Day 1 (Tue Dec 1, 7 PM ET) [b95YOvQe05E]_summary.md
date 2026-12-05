# AI Agent Masterclass — Day 1: Building a Bookkeeping Agent

## Key Topics

- The AI-agent opportunity and business demand
- Tim’s background and examples of people earning with agents
- What the bookkeeping agent does
- Server and Hostinger setup
- Step-by-step Hermes Agent configuration
- Turning the agent into a business sample
- Day 2 details, homework, and Q&A

## 1. Session Overview and Opportunity

- The session was presented as a practical introduction to building an AI agent, with a live build and Q&A.
  - The host said it would run for about an hour, with additional time for questions.
  - The audience grew to more than 1,100 live viewers; the host also said more than 5,000 people had registered.
  - The session was recorded, and the recording and setup materials were to be made available in the School community.
- Tim described the current AI-agent era as comparable to:
  - Bitcoin in 2015.
  - Amazon and Shopify in 2018.
- His argument was that people are still early to the opportunity, but that the window will not remain open indefinitely.
- The session’s core message was that businesses hear they need AI but often do not know how to implement it. A person who can build and set up agents for them can provide that service.
- Tim presented these business statistics, attributing them to Goldman Sachs:
  - **76%** of current business owners already use AI.
  - **14%** have AI running in their core operations.
  - **73%** say they need help setting it up.
  - **93%** of those using AI say it works extremely well.
- He also cited **Upwork 2026** figures:
  - Demand for AI skills increased **109%** or more that year.
  - People doing complex AI work were making **45% more** than the comparison group from the previous year.
- Tim contrasted this service-based opportunity with businesses such as e-commerce, dropshipping, and real estate:
  - Those businesses can require upfront capital for inventory, ads, property, or other investment.
  - Building AI agents was presented as primarily requiring a skill, with a relatively small investment in a server.

## 2. What an AI Agent Does

- Tim distinguished an AI agent from a conversational AI model:
  - A model responds to prompts and supports chat.
  - An agent can perform a job and work autonomously.
- Examples of agent tasks included:
  - Reading and responding to email.
  - Sending invoices.
  - Booking appointments.
  - Answering customers.
- The practical example for this session was bookkeeping and invoicing, which Tim described as essential to businesses.
  - He said that traditional bookkeeping can involve software, staff, accountants, and bookkeepers costing thousands of dollars each month.
  - Tim said that, when running businesses in Canada without AI, he spent **over $150,000 in two or three years** on these services.
- The agent demonstrated in the session was described as handling bookkeeping across Tim’s businesses by:
  - Processing invoices and receipts.
  - Tracking expenses and payments.
  - Supporting accounting queries.
  - Producing a business dashboard from email data.

## 3. Tim’s Background and Credibility

- Tim introduced himself as an AI agent builder, entrepreneur, and content creator.
- He said that he:
  - Worked at **Microsoft** at age **19**.
  - Studied computer science and left university before completing his degree.
  - Had return offers and offers from **Google** and other large technology companies.
  - Has **2 million YouTube subscribers** on **Tech with Tim** and has published more than **2,200 YouTube videos**.
  - Runs a creator talent management agency with about **50 talent**, handling sponsorship deals, especially on YouTube and Instagram.
  - Uses AI in his businesses for tasks including YouTube work, bookkeeping, accounting, and agent-building operations.
- He said he had worked with **Microsoft, IBM, Nvidia, HubSpot, Higgs Field, Flow, Whisper Flow, Anthropic, and OpenAI**.
- He described meeting Microsoft executives at **Microsoft Ignite** in San Francisco the previous week, including:
  - **Kyle Daigle**, identified as COO of GitHub.
  - **Pavin**, identified as an executive vice president of Microsoft or Windows and Devices.
- Tim said that major technology companies are investing heavily in AI builders and small-business agents.

## 4. Examples and Claims About AI-Agent Businesses

Tim shared several member examples to illustrate different ways agents could be used. He cautioned that the results shown were real but **not typical or guaranteed**.

- **Vinu**
  - Had **18 years in lead generation** and was a former startup founder.
  - Built a voice agent for clinic bookings.
  - Tim said Vinu landed an **$8,000 deal** with a monthly retainer in **three weeks**.
  - The approach was to build a simple agent, provide a free sample to a health clinic, demonstrate a call and a booking, and then offer to set it up and run it for the clinic.
- **Hazima / Hems Hazemiahir**
  - Was described as selling a **$1,500 after-hours booking automation** for clinics.
  - The transcript gives different renderings of the name; the host also apologized for possibly mispronouncing it.
- **Vicente**
  - A tutor in Singapore in his early 30s who had never built an AI agent before.
  - Built an agent to automatically mark students’ papers.
  - Charges **$9 per automated grading** or up to **$500 per month**.
  - Tim said it could also let Vicente serve more students within the same working hours.
- **Valentina**
  - Has a full-time job and built **Glow Twin**, an application that finds cheaper alternatives to popular makeup products.
  - The example was uploading an expensive mascara and finding a cheaper option with the same ingredients.
  - Tim said she was in the process of raising money for the application.
- **Jim**
  - A public speaker with **25 years of experience**, whose business had mostly come from word of mouth.
  - Said he did not like marketing himself and did not consider himself a salesperson.
  - Built an agent that sent hundreds of outreach emails.
  - Tim said Jim had a **12% response rate** and thousands of dollars in new business within a few weeks.
  - The agent had sent **135 emails** in the video excerpt, with a **12% response rate**; the excerpt also mentioned **two contracts** out.
- **Tyler**
  - Was described as making **$30,000 per month** running an AI agency.
  - His agency supports companies raising capital by finding prospects and drafting outreach emails for companies and investors.
  - Before using agents, he paid an overseas team to perform this work across different time zones.
  - He said agent orchestration changed his work and gave him more time outside work.
- Tim said the common factor in these stories was taking action, even when the technology or setup was unfamiliar. He emphasized that these examples did not guarantee similar results.

## 5. The Bookkeeping Agent Demonstration

- Tim showed a Hermes agent dashboard with a displayed **$216,000 profit** figure, while clarifying that the dashboard was using demo data.
- The dashboard was described as reading a business’s email and extracting:
  - Receipts, expenses, and invoices.
  - Open and overdue invoice amounts.
  - Invoice statuses, including paid, open, and overdue.
  - Payment and expense information.
  - Average monthly profit and amounts collected.
- Tim demonstrated asking the agent, “Using the accounting tool I installed, tell me how much money I made in November.”
  - The agent returned information about invoices and cash and answered questions using the accounting data.
- He said the agent could later be connected to the user’s own email and data.
- The dashboard was presented as an agentic bookkeeping system, rather than a conventional tool such as **QuickBooks**.
- Tim said the agent could later be asked to create invoices, identify expenses, perform follow-ups, handle bookings, or set reminders.

## 6. Build Approach and Server Rationale

- The build was organized into three phases:
  1. Get a server.
  2. Launch the agent.
  3. Give the agent a job.
- Tim recommended using a server because it:
  - Runs continuously rather than sleeping or losing power like a laptop.
  - Provides an isolated environment that only accesses what is given permission.
  - Can be turned off if something goes wrong.
  - Runs in a data center.
- He said a laptop is less suitable because it may sleep, lose internet or power, and may expose personal files or passwords.
- He also mentioned local AI computers such as a **DGX Spark**, but said these could cost **$5,000, $6,000, $7,000, or $8,000**, were less beginner-friendly, and did not scale as easily to multiple clients.
- Tim said he personally had about **55 servers** running different AI agents.

## 7. Hostinger Offer and Server Purchase Details

- Tim said he partnered with **Hostinger**, where he personally runs servers, and that Hostinger helped make the setup simpler.
- The described setup was intended to require no terminal use, coding, or SSH; it would be done through a guided interface and mouse clicks.
- Tim said AI credits were included through the Hostinger AI router at the time of the session.
- Offer and purchase details given during the session:
  - Use the code **TWT masterclass** for an additional **10% off**.
  - Select **Hostinger App 2** as the recommended option.
  - Choose a plan of **12 months or longer** to use the coupon; the host said **24 months** gave the best deal.
  - Make sure **Hermes Agent** is selected.
  - Do **not** select the additional “Ready to use AI” option; Tim said the credits were already included.
  - The code was described as applying to a **new Hostinger account** and a plan of at least **12 months**.
  - A **30-day money-back guarantee** was mentioned.
  - A **Black Friday sale** was underway, with the host saying it would end soon, though he did not specify the end date.
- Tim said prices could vary by country.
- Other server guidance:
  - Users who had purchased a **KVM 2** server could still proceed; the setup process was described as the same.
  - The team recommended App 2 for this use case, while acknowledging users could choose lower or higher plans.
  - Tim said App 2 could typically run **two or three agents**, depending on the workload.
  - For paying clients, he recommended one client per server to keep client data isolated.
  - He said multiple applications could be hosted on a server.

## 8. Hermes Agent Setup — Steps Given During the Live Build

The following is the order of setup steps presented in the session:

1. **Purchase or open the server**
   - Use the Hostinger link provided in the chat.
   - App 2 was recommended; the host said other plans could also work.
   - Apply **TWT masterclass** if eligible, and choose a plan of **12 months or longer** to use the coupon.

2. **Select Hermes Agent**
   - During deployment, choose **Hermes Agent**, not **Hermes Web UI**.

3. **Choose the AI provider**
   - The easiest option presented was to stay on the **Hostinger AI router** so the included credits could be used.
   - Press **Generate Key**, name the key anything (the examples were “main” or “one”), and continue.
   - Other options mentioned included **OpenAI, Anthropic, xAI, and Gemini**.
   - The host also said users could connect a ChatGPT subscription, subject to the setup options available in the interface.

4. **Wait for the installation**
   - Hostinger was said to take about **three to five minutes** to install the server, though the host noted timing could vary.

5. **Skip Telegram setup**
   - When prompted to connect Telegram, skip it for the live build; it could be configured later.

6. **Open the application and sign in**
   - Press **Open App**.
   - Copy the displayed username and password and use them to sign in to the Hermes dashboard.

7. **Test the agent**
   - Open **Chat**.
   - Send a simple message such as “hello” and confirm that the agent responds.
   - If the default model or provider does not work, Tim said users could configure another model provider through the model settings.

8. **Copy and send the bookkeeping setup prompt**
   - Go to **AI agent builders.co/prompt** to copy the prompt provided for the bookkeeping agent.
   - Paste it into Hermes Agent chat and press Enter.
   - Allow the agent a few minutes to configure the system.
   - Tim said that if setup problems occurred, users could tell the agent to fix them.

9. **Rescan plugins**
   - After the prompt completes, append the following route to the Hermes dashboard URL in the browser and load it:
     - `/API/dashboard/plugin/rescan`
   - The spoken instructions referred to “slash API slash dashboard slash plugins rescan,” while the screen description used the singular route `/API/dashboard/plugin/rescan`.
   - After loading the route, return to the dashboard and refresh it.

10. **Open the accounting dashboard**
    - Look for the new **Accounting** tab in the dashboard’s left-hand navigation.
    - Open it to view the bookkeeping dashboard and demo data.

- If a user selected the wrong setup option, Tim said they could reinstall the operating system and start again.
- If the Hostinger credits were unavailable or exhausted, he said users could configure another provider or connect another model.
- Tim repeatedly said users could consult the recording, starter kit, chat, and School community for help.

## 9. Connecting the Agent to Real Email Data

- Tim did not walk through the full email connection live.
- He gave this abbreviated sequence and directed users to the starter kit for full instructions:
  1. Go to **MCP**.
  2. Authenticate.
  3. Press **Restart Gateway**.
  4. Go to **Chat**.
  5. Paste the one-line instruction, “Hey, continue with the setup.”
  6. Sign in with the email account.
- Once connected, the agent was described as able to use live email data to track invoices, payments, and expenses.

## 10. Turning the Agent into a Client Offer

- Tim described a three-step business model:
  1. Build an agent that does one specific job.
  2. Give one business owner a free sample.
  3. Get paid to set it up properly and keep it running.
- The bookkeeping dashboard was framed as a sample that could be shown to a business owner, rather than a complete solution for every business.
- The suggested opening was: “Hey, I set up an AI employee for you, keeps track of your invoices, keeps track of your expenses. Do you want it? I can give it to you for free.”
- Tim compared this to a Costco sample: a business owner tries a small demonstration, sees its value, and may then pay for a fuller setup.
- He said users could use the same prompt to create the sample; they did not need to build something new for the demonstration.
- For a paying client, Tim recommended setting up a **new server** for that client:
  - Have the client sign in with their email.
  - Do the setup with them on a call.
  - Give them the credentials.
  - Configure the server so it runs for them.
  - Prefer one client per server to isolate data.
- He said not every business needs bookkeeping and accounting; the sample helps establish credibility before learning the business’s actual needs and proposing a solution.

## 11. Day 2 and Homework

- Day 2 was announced for the **same time the following day**.
  - The host gave the start time as **6:55 PM Eastern** in one announcement and **7:00 PM Eastern** in the closing remarks.
  - He asked attendees to convert the time to their time zone and arrive early.
- Day 2 was described as shorter and not involving technical setup. It would cover:
  - How to get paid for an agent implementation.
  - How to understand a business’s problems and present a solution.
  - What to say and what to charge.
  - A breakdown of a **$10,000 deal**.
  - A **$10,000 deal playbook** for people attending live.
  - A **MacBook giveaway** for eligible attendees who were live for both days.
- The host said Day 2 would be **live only**, with no replay for non-VIP attendees. He said VIP members would receive the recording.
- Homework: write down **three business owners** the attendee knows or could contact, and bring that list to Day 2.
  - Examples included a family friend who owns a business or a relative with a car dealership.
- Attendees were encouraged to join the free **School community**, which Tim said had about **13,500 members**. He said it would contain the recording, starter kit, Day 2 information, and a place to ask questions and share progress.

## 12. Q&A and Troubleshooting Notes

- **If the provider or credits fail:** Configure another model provider. Tim said the team could assist through the community.
- **If the wrong installation option was selected:** Reinstall the server operating system and repeat the setup.
- **If a user has a KVM 2 server:** Tim said it was acceptable and the setup process was the same.
- **If a user wants multiple agents:** A server may support multiple agents depending on its size; App 2 was said to typically support two or three. One client per server was preferred for data isolation.
- **If building locally:** Tim said it was possible, but less reliable because a local computer can turn off, is not isolated, and may expose files.
- **If School is inaccessible:** Tim suggested trying a VPN.
- **If users needed setup assistance:** Tim directed them to the School community, the recording, the starter kit, and the event chat. He said team members were available to help.

## Action Items / Next Steps

1. If building the demo, get a server and follow the Hermes Agent setup steps in order.
2. Copy the bookkeeping prompt from **AI agent builders.co/prompt**, install it, and verify that the **Accounting** dashboard appears.
3. Use the starter kit for the full email connection instructions; connect an email only when ready to use real data.
4. Join the free School community for the recording, starter kit, support, and Day 2 information.
5. Write down **three business owners** who could be potential recipients of a free sample.
6. Attend Day 2 live at the announced Eastern time—**6:55 PM** was given in one announcement and **7:00 PM** in the closing remarks—and bring the list of business owners.