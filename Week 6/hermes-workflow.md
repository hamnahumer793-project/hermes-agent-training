# My Hermes workflow idea

I haven't built or connected Hermes yet. This is my plan for how it could help, while I still make the decisions.

## My main idea: one shared block
I keep one shared block for the classroom, board, Amina and voice. It stays the same for every clip. Only the clip part (her actions and words) changes.

I think this will help keep the scene consistent and reduce problems like overlapping or the letter A moving. I still need to check every clip, because the block can't guarantee a correct result.

## Steps
1. I approve the script.
2. Hermes puts the shared block together with one clip part.
3. I read the prompt and approve it.
4. One clip is generated.
5. I watch it for overlap, board changes, Amina's look and speech.
6. If it's good, I save it. If not, I change the clip part and try again. I only change the shared block if the same problem keeps coming back.
7. Hermes notes the tries and credits.
8. The approved clips are joined with FFmpeg.
9. The video is checked with ffprobe.
10. I watch it and give the final approval.

## What I do now and what could be automatic
Now I do this by hand. Later, Hermes could combine the prompt parts, log credits, sort files and run FFmpeg and ffprobe. Approving scripts, prompts and videos stays with me.

## If something goes wrong
If a command fails, I check the folder and file names. If there aren't enough credits, or I would go over 50 in a day, I stop. I don't buy more without approval.

## Practice run
I joined my existing French clips without using credits. The final video was 32 seconds long.
