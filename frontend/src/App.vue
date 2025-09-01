<template>
  <div class="tmdb-app-root">
    <!-- Show loading until movieData is ready -->
    <div v-if="!movieData" style="color:white; text-align:center; padding:2rem;">
      Loading movie details...
    </div>
  <div v-else class="tmdb-container">
    <!-- Main section -->
    <div class="tmdb-main">
      <div class="tmdb-poster-block">
        <img class="tmdb-poster-image" :src="movieData.posterUrl" :alt="movieData.title" />
        <div class="tmdb-movie-details">
          <div class="tmdb-title">
            {{ movieData.title }} <span>({{ movieData.releaseYear }})</span>
          </div>
          <div class="tmdb-info-bar">
            <span class="tmdb-cert">{{ movieData.certification }}</span>
            <span>{{ movieData.releaseDate }}</span>
            <span>{{ movieData.genres.join(', ') }}</span>
            <span>{{ movieData.duration }}</span>
          </div>
          <div class="tmdb-user-score-block">
            <div class="tmdb-user-score-circle">
              <span class="tmdb-user-score-value">{{ movieData.userScore }}%</span>
            </div>
            <span class="tmdb-user-score-label">User Score</span>
          </div>
          <div class="tmdb-emoji-bar">
            <span
              v-for="e in emojiBar"
              :key="e.title"
              class="tmdb-emoji"
              :title="e.title"
            >{{ e.emoji }}</span>
            <span class="tmdb-vibe">What's your Vibe?</span>
          </div>
          <div class="tmdb-actions-row">
            <button class="tmdb-action-btn" title="Options"><span>&#x22EE;</span></button>
            <button class="tmdb-action-btn" title="Favorite"><span>&#x2661;</span></button>
            <button class="tmdb-action-btn" title="Add to List"><span>&#x2795;</span></button>
            <button class="tmdb-trailer-btn">► Play Trailer</button>
          </div>
          <div class="tmdb-tagline">{{ movieData.tagline }}</div>
          <div class="tmdb-overview-header">Overview</div>
          <div class="tmdb-overview-txt">{{ movieData.overview }}</div>
          <div class="tmdb-credits-section">
            <div class="tmdb-credit-col">
              <strong>{{ movieData.directors.join(', ') }}</strong><br />Director, Writer
            </div>
            <div class="tmdb-credit-col">
              <strong>{{ movieData.writers.join(', ') }}</strong><br /> Writer
            </div>
          </div>
        </div>
      </div>

      <!-- Cast -->
      <div style="margin-top: 2.3em; margin-bottom: 2em">
        <div style="font-weight: bold; font-size: 1.12em; margin-bottom: 0.5em">Top Billed Cast</div>
        <div class="tmdb-cast-list">
          <div class="tmdb-cast-card" v-for="(c, idx) in movieData.cast" :key="c.name">
            <img class="tmdb-cast-img" :src="movieData.castImages[idx]" :alt="c.name" />
            <div class="tmdb-cast-info">
              <div class="tmdb-cast-name">{{ c.name }}</div>
              <div class="tmdb-cast-char">{{ c.character }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- Discussions -->
      <div style="margin-bottom: 2em">
        <div class="tmdb-social-tabs">
          <span>Discussions 66</span>
          <span style="color: #aaa; border-bottom: none">Reviews 0</span>
        </div>
        <div class="tmdb-social-discussions">
          <div
            v-for="(item, idx) in socialSections[0].items"
            :key="idx"
            class="tmdb-social-discussion-card"
          >
            <div class="tmdb-social-discussion-title">{{ item.title }}</div>
            <div class="tmdb-social-discussion-meta">
              Open · {{ item.replies }} replies · {{ item.date }} by {{ item.author }}
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Sidebar -->
    <div class="tmdb-sidebar">
      <div style="font-weight: bold; margin-bottom: 0.65em">Status</div>
      <div style="margin-bottom: 0.9em">{{ movieData.status }}</div>
      <div style="font-weight: bold; margin-bottom: 0.5em">Original Language</div>
      <div style="margin-bottom: 0.9em">{{ movieData.language }}</div>
      <div style="font-weight: bold; margin-bottom: 0.5em">Budget</div>
      <div style="margin-bottom: 0.9em">{{ movieData.budget }}</div>
      <div style="font-weight: bold; margin-bottom: 0.5em">Revenue</div>
      <div style="margin-bottom: 1.25em">{{ movieData.revenue }}</div>
      <div style="font-weight: bold; margin-bottom: 0.65em">Keywords</div>
      <div class="tmdb-keywords-block">
        <span v-for="k in movieData.keywords" :key="k" class="tmdb-keyword-tag">{{ k }}</span>
      </div>
      <div style="display: flex; gap: 1em; margin-top: 1.2em; font-size: 1.45em">
        <i class="fab fa-facebook-f" style="cursor: pointer"></i>
        <i class="fab fa-twitter" style="cursor: pointer"></i>
        <i class="fab fa-instagram" style="cursor: pointer"></i>
        <i class="fas fa-globe" style="cursor: pointer"></i>
      </div>
    </div>
  </div>
  </div>
</template>

<script>
export default {
  name: "DynamicTMDBMoviePage",
  data() {
    return {
      movieData: null,
      emojiBar: [
        { emoji: "😎", title: "Cool" },
        { emoji: "😂", title: "Funny" },
        { emoji: "😍", title: "Love" },
      ],
      socialSections: [
        {
          tab: "Discussions",
          items: [
            {
              title: "Re-watching the MCU in timeline order #12",
              author: "tmdb53400018",
              replies: 3,
              date: "Mar 14, 2021",
            },
            {
              title: "Best Scenes",
              author: "tmdb24547891",
              replies: 2,
              date: "Apr 20, 2020",
            },
            {
              title: "The biggest problem is the middle of the movie",
              author: "Fergoose",
              replies: 4,
              date: "Dec 29, 2019",
            },
          ],
        },
      ],
    };
  },
  async mounted() {
    const apiUrl = "https://www.omdbapi.com/?i=tt3896198&apikey=d2132124";
    try {
      const response = await fetch(apiUrl);
      const data = await response.json();
      if (data.Response === "True") {
        this.movieData = this.mapOmdbData(data);
      } else {
        console.error("Error fetching movie:", data.Error);
      }
    } catch (error) {
      console.error("Fetch error:", error);
    }
  },
  methods: {
  mapOmdbData(data) {
    console.log(data)
    return {
      posterUrl: data.Poster !== "N/A" ? data.Poster : "",
      title: data.Title,
      releaseYear: parseInt(data.Year) || new Date(data.Released).getFullYear(),
      certification: data.Rated,
      releaseDate: data.Released,
      genres: data.Genre ? data.Genre.split(", ") : [],
      duration: data.Runtime,
      userScore: data.imdbRating
        ? Math.round(parseFloat(data.imdbRating) * 10) // IMDb 7.6 → 76
        : 0,
      tagline: "", // OMDb doesn't provide tagline
      overview: data.Plot,
      directors: data.Director ? data.Director.split(", ") : [],
      writers: data.Writer ? data.Writer.split(", ") : [],
      charactersBy: [], // not available from OMDb
      keywords: data.Awards !== "N/A"
        ? data.Awards.split(".")[0].split(", ")
        : data.Actors.split(", "), 
      budget: "N/A", // OMDb doesn't provide budget
      revenue: data.BoxOffice && data.BoxOffice !== "N/A" ? data.BoxOffice : "N/A",
      status: "Released", // OMDb doesn’t provide status
      language: data.Language,
      // Build a simple cast list
      cast: data.Actors
        ? data.Actors.split(", ").map((actor) => ({
            name: actor,
            character: "Unknown", // OMDb doesn’t give character names
          }))
        : [],
      castImages: [], // OMDb doesn’t have cast photos
      ratings: data.Ratings || [],
    };
}

  },
};
</script>

<style scoped>
body, .tmdb-app-root {
          background: #283655;
          color: #fff;
          font-family: 'Segoe UI', Arial, sans-serif;
        }
        .tmdb-container {
          max-width: 1200px;
          margin: 0 auto;
          display: flex;
          flex-wrap: wrap;
          padding: 2rem 0;
        }
        .tmdb-main {
          flex: 1 1 690px;
          padding: 0 1rem 1rem 1rem;
        }
        .tmdb-sidebar {
          flex: 1 1 320px;
          background: #f6f7fa;
          color: #293655;
          border-radius: 14px;
          margin: 1rem 0 0 0.5rem;
          padding: 1.4rem 1.3rem;
          min-width: 260px;
        }
        .tmdb-poster-block {
          display: flex;
          gap: 2.4rem;
          align-items: flex-start;
          flex-wrap: wrap;
        }
        .tmdb-poster-image {
          width: 240px;
          max-width: 95vw;
          height: 340px;
          border-radius: 14px;
          object-fit: cover;
          box-shadow: 0 7px 32px #19193e;
        }
        .tmdb-movie-details {
          flex: 1 1 350px;
        }
        .tmdb-title {
          font-size: 2rem;
          font-weight: 700;
        }
        .tmdb-title span {
          font-weight: 400;
          color: #b8cadc;
        }
        .tmdb-info-bar {
          display: flex;
          flex-wrap: wrap;
          gap: 1rem;
          font-size: 1rem;
          margin: 0.35em 0 0.6em 0;
        }
        .tmdb-cert {
          background: #314067;
          border-radius: 8px;
          font-weight: 600;
          font-size: 0.95rem;
          padding: 2px 10px;
        }
        .tmdb-user-score-block {
          display: flex;
          align-items: center;
          gap: 0.7em;
          margin-bottom: 1em;
        }
        .tmdb-user-score-circle {
          background: #304a6e;
          border-radius: 50%;
          width: 56px;
          height: 56px;
          display: flex;
          align-items: center;
          justify-content: center;
        }
        .tmdb-user-score-value {
          font-weight: bold;
          font-size: 1.6rem;
          color: #ffe873;
        }
        .tmdb-user-score-label {
          color: #7be0df;
          font-size: 1.08rem;
        }
        .tmdb-actions-row {
          display: flex;
          gap: 1.1em;
          margin-bottom: 1em;
          flex-wrap: wrap;
        }
        .tmdb-action-btn {
          background: #1e273d;
          color: #fff;
          border: none;
          border-radius: 50%;
          width: 42px;
          height: 42px;
          display: flex;
          align-items: center;
          justify-content: center;
          font-size: 1.35rem;
          cursor: pointer;
          box-shadow: 0 2px 8px #142030;
        }
        .tmdb-trailer-btn {
          background: #294459;
          color: #ffe873;
          border: none;
          border-radius: 22px;
          padding: 0.6em 1.7em;
          margin-left: 0.7em;
          font-size: 1rem;
          font-weight: bold;
          cursor: pointer;
        }
        .tmdb-emoji-bar {
          display: flex;
          gap: 0.7em;
          align-items: center;
          margin-bottom: 1em;
        }
        .tmdb-emoji {
          font-size: 2em;
          cursor: pointer;
          transition: transform 0.1s;
        }
        .tmdb-emoji:hover {
          transform: scale(1.25);
        }
        .tmdb-vibe {
          background: #21395d;
          padding: 0.18em 0.54em;
          border-radius: 14px;
          color: #b8cadc;
          font-size: 1em;
          margin-left: 0.5em;
          font-weight: 500;
        }
        .tmdb-tagline {
          color: #bfefff;
          font-style: italic;
          margin-bottom: 0.3em;
          font-size: 1.13em;
        }
        .tmdb-overview-header {
          font-weight: 600;
          margin-bottom: 0.23em;
          color: #e8d889;
        }
        .tmdb-overview-txt {
          font-size: 1.13em;
          margin-bottom: 1.1em;
        }
        .tmdb-credits-section {
          display: flex;
          flex-wrap: wrap;
          gap: 2.2em;
        }
        .tmdb-credit-col {
          min-width: 180px;
        }
        .tmdb-credit-col strong {
          color: #ffd82b;
        }
        .tmdb-credit-list {
          list-style: none;
          padding-left: 0;
          margin: 0.3em 0;
          column-count: 1;
        }
        .tmdb-cast-list {
          display: flex;
          gap: 0.95em;
          overflow-x: auto;
          padding-bottom: 0.5em;
          margin-bottom: 1.65em;
        }
        .tmdb-cast-card {
          background: #fff;
          color: #133068;
          min-width: 140px;
          max-width: 140px;
          border-radius: 10px;
          box-shadow: 0 2px 14px #15203220;
          display: flex;
          flex-direction: column;
          align-items: center;
          padding: 0.9em 0.45em 0.9em 0.45em;
          flex: 0 0 auto;
        }
        .tmdb-cast-img {
          width: 54px;
          height: 54px;
          border-radius: 50%;
          object-fit: cover;
          margin-bottom: 0.7em;
        }
        .tmdb-cast-info {
          text-align: center;
        }
        .tmdb-cast-name {
          font-weight: bold;
          margin-bottom: 0.2em;
        }
        .tmdb-cast-char {
          font-size: 0.97em;
          color: #214676;
        }

        .tmdb-social-tabs {
          display: flex;
          gap: 1.8em;
          border-bottom: 2px solid #eaeaea;
          padding-bottom: 0.6em;
          margin-bottom: 1em;
          font-size: 1.1em;
        }
        .tmdb-social-tabs span {
          cursor: pointer;
          color: #19349b;
          border-bottom: 2px solid #19349b;
          font-weight: 500;
        }
        .tmdb-social-discussions {
          margin-bottom: 2em;
        }
        .tmdb-social-discussion-card {
          background: #fafafd;
          color: #1c3257;
          border-radius: 7px;
          margin-bottom: 0.7em;
          padding: 0.7em 1em;
          box-shadow: 0 2px 7px #c3c7e0;
        }
        .tmdb-social-discussion-title {
          font-weight: bold;
        }
        .tmdb-social-discussion-meta {
          font-size: 0.93em;
          color: #58678a;
        }
        .tmdb-keywords-block {
          display: flex;
          flex-wrap: wrap;
          gap: 0.34em;
          margin-bottom: 1.1em;
        }
        .tmdb-keyword-tag {
          background: #e9eff6;
          color: #19349b;
          padding: 0.19em 0.71em;
          border-radius: 10px;
          font-size: 0.93em;
          margin-bottom: 0.2em;
        }
        @media (max-width: 900px) {
          .tmdb-container {
            flex-direction: column;
          }
          .tmdb-sidebar {
            margin-left: 0;
          }
        }
        @media (max-width: 650px) {
          .tmdb-poster-block {
            flex-direction: column;
            align-items: center;
            gap: 1.15em;
          }
          .tmdb-title {
            font-size: 1.2rem;
          }
        }
        @media (max-width: 500px) {
          .tmdb-cast-card {
            min-width: 110px;
            max-width: 110px;
          }
          .tmdb-cast-img {
            width: 37px;
            height: 37px;
          }
          .tmdb-poster-image {
            width: 140px;
            height: 190px;
          }
        }
</style>