# Stickman Outlier Video Pipeline

## Fix the series before researching

- Fix one genre, one target viewer and one monetization exit before the first research run, and record them in the series brief in [templates](references/templates.md). Research without a fixed genre produces ideas that cannot become a series.

- Default to 65 to 80 second vertical videos at 720x1280 or higher, because that length clears the one minute threshold some platforms require for view rewards while staying short enough to finish.

- Treat ad revenue as a bonus and name the primary exit, such as sending viewers to a product, service or paid content, or client explainer work. Short form ad rates alone rarely carry a series.

- Stop at making each video and wait for the user evaluation before posting, applying or publishing anything. A hint is not approval.

## Find outlier videos from small channels

- Generate about 20 search keywords for the genre across viewer worries, life scenes, age and role, and comparisons, then pick the 5 most promising before collecting.

- Collect candidate videos from search results, a connected analytics tool when available, or screenshots the user provides. Record title, URL, views, subscriber count, publish date and channel for every candidate in the research log in [templates](references/templates.md).

- Score every candidate with three ratios. Subscriber ratio is views divided by subscribers, usual ratio is views divided by the channel median views, and freshness is days since publish.

- Call a video an outlier candidate only when subscribers are 5,000 or fewer, views are 50,000 or more, both ratios are 3 or higher, and it was published within 30 days. Adjust the thresholds only with a recorded reason, such as a very small genre.

- Never invent a number that could not be read. Write unknown, exclude the candidate from ratio ranking, and say so in the report.

- Re-read the top 10 candidates on their video and channel pages and recompute both ratios before ranking. Watch for dropped digits such as a missing ten thousand unit, which is the most common collection error.

- Open the top 3 candidates personally in the browser and confirm the numbers on screen. A table produced from search snippets alone is not verified.

- Report the funnel honestly with counts at each stage, such as collected, over the view floor, and passing all conditions. A day with no candidate is a valid result, and forcing candidates out of weak data poisons every later step.

## Extract the pattern, not the video

- Break each outlier into target viewer anxiety or desire, title pattern, opening seconds, structure, countable elements such as a numbered list of reasons, and the ending.

- Compare each outlier with a weak video from the same channel and record what differs. The difference inside one channel isolates the pattern from channel fame.

- Trust a pattern only when it appears across several channels. One channel hit can be luck, news timing or an existing audience.

- Separate hits driven by news or a one time event from repeatable patterns, and exclude the news driven ones from pattern extraction.

- Convert the pattern into 10 original ideas by changing the topic, and score each idea on viewer pain, title strength, visual feasibility for stickman acting and motion graphics, and fit with the monetization exit. Produce the top 1 or 2.

- Change the question, the development and the ending in every produced video. Borrowing a pattern is fine, but near identical videos risk mass produced content demonetization and copyright trouble.

## Produce stickman plus motion graphics plus living world

- Write the script first with a hook in the first 2 seconds that names the target viewer or the question, then a scene table using [templates](references/templates.md) before rendering anything.

- Give every scene a stickman action, a motion graphics element such as kinetic type, a chart, an icon or a sticker caption, and a living world element. A scene missing one of the three is not finished.

- Build the living world layer into every pattern by default. Characters breathe and blink, reactions have a short delay, backgrounds and props keep moving, ambient sound stays present, and prop state carries across scenes.

- Lock the character identity across the series with fixed markers, proportions and colors, and keep one voice profile per character. Consistency is what makes a series recognizable.

- Render with code, such as Canvas, Remotion or a Python and ffmpeg pipeline, and keep the render script with the episode so fixes re-render only the affected scene. The tested starting point is `scripts/render_sample.py` in this skill folder, which produced a 12 second sample with walking, pointing, thinking and waving poses, kinetic type, a growing bar chart, sticker captions, breathing, blinking, swaying plants and rising steam.

- Use only CC0 or self synthesized music and sound effects, and include background music matched to the theme in every video.

- Time captions from the finished narration audio when narration exists, and state plainly when a voice is synthesized rather than recorded.

## Check before delivering

- Watch the finished video once through and check the opening names the viewer or question, the countable elements stay trackable to the end, and no stretch of 3 seconds feels frozen unless the pause is deliberate.

- Check the video against the extracted pattern item by item and report mismatches instead of silently shipping them.

- Verify duration, resolution, audio presence and file integrity with ffprobe, and inspect extracted frames visually before calling the video done.

- Deliver the video file itself in chat as a playable attachment, not a link to a page where it may not play.

## Post, measure and feed back

- Post only after the user approves the exact video and copy, and verify each post went out on each platform.

- Record views, retention, shares and follows per 1,000 views for every episode in the results log in [templates](references/templates.md), at a fixed age such as 7 days after posting.

- Judge a genre after about 10 episodes. Cut it when response is near zero, and double down on the pattern behind the strongest episode when one stands out.

- Run research on a schedule only when the user asks for recurring work, and include the stop condition and the no candidate rule in the job instructions.

- Review the pattern list weekly, retire patterns that stopped working, and keep the research log as the single record so later runs resume instead of re-deriving.

## Available connectors

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for publishing and reading results on Instagram when connected.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [YouTube](https://www.youtube.com/) for searching candidate videos and verifying views and subscriber counts on video and channel pages. Carry the keyword list and candidate URLs into `browser.browse` and verify every number on screen before ranking.

## Alternatives for better results

- Collect candidates from several keyword angles in parallel when the genre is broad, then merge and deduplicate before scoring.

- Prefer a genre where stickman acting and charts carry the explanation, such as everyday psychology, money behavior, history or science, over genres that need real footage or real faces.
