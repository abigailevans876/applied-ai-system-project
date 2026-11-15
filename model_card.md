# Model Card: VibeFinder

## 1. Model Name

**VibeFinder 1.0**

## 2. Goal / Task

VibeFinder ranks songs by how well their labels and energy match a user's preferences. It suggests a top-five list from a small catalog. It does not predict whether someone will truly like a song.

## 3. Data Used

The catalog contains 18 hand-created songs. Each song has a title, artist, genre, mood, energy, tempo, valence, danceability, and acousticness. The current command-line profiles use genre, mood, and energy. The catalog is small and does not include real listening history, likes, skips, lyrics, or user feedback.

## 4. Algorithm Summary

The system gives 2 points for an exact genre match and 1 point for an exact mood match. It also gives up to 2 points for energy close to the user's target. The closer the energy values are, the more points the song gets. Other numeric features can add smaller similarity bonuses when a profile includes them. Finally, the system sorts songs from highest score to lowest and returns the top five.

## 5. Observed Behavior / Biases

Genre and energy can outweigh a mood that does not match. For example, the conflicting profile asks for pop and a sad mood, but there are no sad songs in the catalog. It still ranks *Gym Hero* and *Sunrise City* highly because they match pop and have high energy. The sample catalog also has more songs in some genres and moods than others, so a listener's options depend on what was included. Song labels are simplified and may not capture how different people hear the same music.

## 6. Evaluation Process

I ran four profiles: High-Energy Pop, Chill Lofi, Deep Intense Rock, and Conflicting Mood. I compared their top-five lists and checked the scores and explanations printed by the program. High-Energy Pop put *Sunrise City* first, while Chill Lofi put *Library Rain* first. That change makes sense because the profiles favor different genres, moods, and energy levels. Deep Intense Rock put *Storm Runner* first, while the conflicting pop-and-sad profile put *Gym Hero* first. That was a useful surprise: because no sad song exists, the missing mood match does not subtract points, so pop and energy still determine the ranking.

I also tried an experimental scoring calculation that halved the genre bonus and doubled the energy weight. Energetic songs from other genres became more competitive for the pop profile. The lofi profile still favored its matching lofi songs, since they matched both genre and mood. This showed that changing weights changes the ranking, but does not solve gaps in the catalog.

## 7. Intended Use and Non-Intended Use

VibeFinder is for learning how a simple, explainable recommender scores and ranks songs. It is not designed for real streaming decisions, clinical or emotional advice, or claims about what a person will enjoy. It has too few songs and no real listener data to make reliable personal predictions.

## 8. Ideas for Improvement

- Add more songs and a wider range of genres and moods, including moods missing from the current catalog.
- Collect optional likes and skips so a listener's feedback can improve their profile.
- Add a diversity rule so the top results do not all come from one genre or sound.

## 9. Personal Reflection

My biggest learning moment was seeing that a clear scoring formula can create believable recommendations, but can also behave unexpectedly when a profile asks for a mood missing from the catalog. AI tools helped me implement and explain the scoring process. I still needed to run the program and check its actual output, because the documented behavior and the weights need to match the code. I was surprised that a simple combination of genre, mood, and energy could feel personalized, even though it does not understand music or a listener. If I continued the project, I would add more representative songs and use likes and skips to learn from real feedback.
