The Namma Space competition by Techfest, IIT Bombay challenges participants to build an end-to-end intelligent spatial engine that converts standard smartphone captures of indoor spaces into interactive 3D digital twins. Instead of static 2D blueprints, the platform enables remote virtual walkthroughs, spatial Point of Interest (POI) search, and optimal non-colliding indoor pathplanning. Top performers achieving the full end-to-end pipeline with AR navigation will also be considered for full-time job opportunities at Juspay. Bring your innovation to life at Techfest, IIT Bombay, Asia's largest science and technology festival.



Structure

The competition consists of two online rounds followed by an on-site final presentation at IIT Bombay.



Eligibility: Open to all students with a valid institutional ID. Cross-institutional teams are permitted.



Team size: Maximum 4 members per team.



Round 1: 3D Reconstruction \& Roaming (Online): Teams map their own indoor space following their custom Standard Operating Procedure (SOP) and submit a technical abstract, proof of concept web viewer link, code repository, and a 3-5 minute demo video showing free-roaming capabilities.



Round 2: POIs \& Navigation (Online): Shortlisted teams update their web app to support interactive spatial Point of Interest (POI) tagging, search indexing, and obstacle-aware desktop pathfinding navigation, along with a demo video.



Round 3: On-Site Capture \& Live Finale (IIT Bombay Campus): Qualifying teams capture a new venue on the IIT Bombay campus on Day 1, reconstruct the 3D twin, annotate POIs, and deploy the web platform. Day 2 features a 10-minute live pitch demo and 5-minute technical Q\&A with judges.



Timeline

Last Date of Registration - 15th October 2026



Round 1 Submission Deadline - 31st October 2026



Round 1 Results Announcement - 10th November 2026



Round 2 Submission Deadline - 30th November 2026



Round 2 Results / Finalist Announcement - 7th December 2026



Round 3 (On-Site Capture \& Processing) - 16th December 2026



Round 3 (Live Pitch \& Technical Q\&A) - 17th December 2026"



Rules

Teams must register online at techfest.org to receive a unique Team ID for all future references.



The organizers' and judges' decisions are final and binding. Techfest reserves the right to verify participant details.



Techfest, IIT Bombay, is not responsible for late, lost, or misdirected entries.



Solutions must be the team's original work. Open-source tools/libraries must comply with relevant licenses and be credited in the technical abstract.



Supplementary links or drive materials must be neatly organized inside a single master PDF document inside the submission folder.



"1. Teams must register online at techfest.org to receive a unique Team ID for all future references.



2\. The organizers' and judges' decisions are final and binding. Techfest reserves the right to verify participant details.



3\. Techfest, IIT Bombay, is not responsible for late, lost, or misdirected entries.



4\. Solutions must be the team's original work. Open-source tools/libraries must comply with relevant licenses and be credited in the technical abstract.



5\. Supplementary links or drive materials must be neatly organized inside a single master PDF document inside the submission folder.



6\. All technical and procedural queries must be submitted directly through the Techfest Competition Portal under the Doubt section.



7\. Official announcements will be made via email ([email removed]). Queries submitted via email will not be entertained."



On the Namma Space page on the techfesst website: Round 1 Submission

Paste the link to your submission. You can update it any time before the deadline.



Submission URL

https://...

Submit


Team Management

Team ID

TM-2B1D2B59B4C

mcarkade

Complete

Abhinav Pullela

[email removed]

Leader

Siddhant Singh

[email removed]

Make Leader

Remove

Naman Mittal

[email removed]

Make Leader

Remove

Yarnav Tanwar

[email removed]

Make Leader

--------------------------


Your Competition ID

NAMM-D6FDB7444708



Use my chrome borwser as needed 





WhatsApp community dump (As of Oct 22nd morning) 


1. you mentioned compute for the on-site round. What GPU, how many hours, on campus or remote, and may we install our own CUDA stack?

2\. How many hours do we have on Day 1 from first access to the venue until the demo must be deployed?

3\. Is a phone app acceptable as the capture stage if the fusion, training, navigation, and viewer are ours, and the app is credited?

4\. Must the reconstruction be faithful to the scan? Is generative fill of unseen rooms or furniture allowed, or does that hurt fidelity?

5\. If our SOP asks for a floor plan of the assigned venue, will one be provided? May we place a 1 m marker and remove it after capture?

6\. Will the Day 1 space be empty of people? Should we expect more than one floor and stairs?

7\. On site, may we bring the capture iPhone, a laptop, a charger, and a tape, and is venue power and internet available?

8\. For the AR bonus, does a WebXR page count, or do you expect a native app? Whose phone runs it?

9\. On site, are POI names given to us, or do we label from signage?

10\. Does the Round 1 viewer have to stay public on the internet, and must it run on integrated graphics?

11\. How large may the sample capture in the test directory be? Is a Drive link to the raw frames acceptable inside the setup instructions?

12\. Is human labeling of POI names and a manual correction of the walkable mask allowed, given that hand-modelling the mesh is not?

13\. Kindly confirm in writing the verbal guidance that a one-to-two-day local train is acceptable when the result is photoreal, and that a fast low-quality model is not what you want.

and for Rounds 1 and 2, may a hosted API (Marble, Luma, Polycam cloud, or similar) produce the model the judges open, if we also show a local train? Or must the submitted viewer be produced by our own pipeline?

Once we demonstrate that reconstruction is possible using free models without a server, albeit with reduced quality, would we have access to IIT Bombay’s GPU infrastructure or support for the cost of using other GPU servers to improve the results? And by which round we will gain access to it?

I was thinking, wouldn’t we need to plan the GPU setup in advance so we can integrate it into our project smoothly?

Most CUDA techniques used are plug-and-play.

You can use Google Cloud's Server as a CUDA client

using the free credits

Yeah, we can definitely use Google Cloud with free credits for now. I was just thinking about Round 3, where we might need extensive GPU resources for high-quality reconstruction. How would we manage that at that stage?

That's mostly the Juspay and IIT Bombay coordination's choice

1 and 2 - Compute \& Day 1 Schedule: Details on compute will be shared after the Round 1 submission.

3 - Phone App for Capture: Which app do you plan to use, and what exactly does it do beyond capturing photos or videos? Please share the details so we can confirm its acceptability.

4 - Reconstruction Fidelity: The reconstruction does not need to be completely faithful to the scan, but it should resemble reality as closely as possible.

5 - Floor Plan: No floor plan will be provided. Teams will receive the venue's basic rough dimensions and a rough floor plan and teams must construct the actual floor plan that their model accept as input themselves. Define your own SOP for collecting the data needed to reconstruct the venue in 3D.

6 - People and Floors: The venue may have people present. If your algorithm struggles with people, you may scan during off-peak hours. Expect multiple floors.

7 - Facilities: Basic facilities will be available at the venue.

8 - AR Bonus: A native app is not required; a WebXR-based solution is acceptable.

9 - POI Names: POI names will be provided on-site to teams that qualify after Round 2.

10 - Hosting: It would be good if you could host the viewer.

11 - Sample Data: Submit the inputs used for the 3D reconstruction.

12 - Human Labelling: Human labelling of POIs is allowed.

13 - Training Time: A local training run of one to two days is acceptable, provided the result is photorealistic. The reconstruction will also be evaluated after the Round 1 submission.

No, commercial or non-open-source platforms are not allowed, you must 3d reconstruct locally, or some compute credits you can use.

The app that I want to ask about is record3d or stray scanner, which I can hse to capture Lidar images from my phone which cannot be utilized via a browser based interface

Yes

you can use that, but does your mobile has builtin Lidar sensor?

I think after 12 all models have lidar

All pro models and also get it confirmed because as far as i know camera and lidar dont work simultaneously

Yeah which is why I figured out a solution to get the best of both simultaneously

I’ll be developing a xcode based app alongside to take the Lidar scans but it won’t be ready by round 1 deadline

So i have to use one of these apps

The one i’m working on will have 60fps, but it’ll capture one frame in lidar and one with the camera.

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

In the meeting we were told we could use external sensors as well?

That is fine, you can use the tools available at your hand, if you are able to reconstruct without LIDAR , this will be given more weightage, but it needs to be close to with LIDAR.

Would there be any weighting or priority given to an SOP based on its ease of use? For example, if a standard photo or video capture method produces reconstruction quality comparable to that of more complex SOPs, would the simpler method be given a higher priority?



WhatsApp continuation (22 Oct 2026, from user screenshots). Organizer replies are from Piyush Banka ([phone removed]).

Vihaan Vakharia (1:57 am): the ease-of-use question above.

Piyush Banka (10:08 am, organizer): "First is the quality of 3d reconstruction, two 3d reconstructed spaces have same quality and one SOP is much simpler then they will be given weightage, as log as you are not compromising on output."

Harshit Bery (10:09 am): "So, does that mean if my SOP is just one command run over a video, that would make more weightage given to mine? If my output has no compromises on quality."

Ajitesh 2501AI35 (10:14 am): "Would weightage be also given to the time taken to reconstruct the 3D scene and how easy is it to run on a local laptop, and also how fast the 3d scene renders?"

Piyush Banka (10:18 am, organizer): "I would suggest not to focus on weightage, focus on quality of 3d reconstruction whatever tools are at your disposal, assessment will be fair, don't worry about that."

Piyush Banka (10:19 am, organizer): "focus on large spaces, multiple floors and rooms"

Takeaways: reconstruction quality ranks first; a simpler SOP wins only at equal quality; organizers want large spaces with multiple rooms and floors, even in Round 1.

