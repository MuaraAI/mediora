# Building a Music App with `mediora serve`

Start the local Mediora Music API server:

```bash
./mediora serve --host 127.0.0.1 --port 8080
```

## Web / JavaScript / React Native

```js
const BASE = "http://127.0.0.1:8080"

// 1. Search official YouTube Music songs
const searchRes = await fetch(`${BASE}/api/search?q=let+it+happen&type=song&limit=10`)
const { results } = await searchRes.json()
const track = results[0]

// 2. Play directly in <audio> (uses 302 redirect + native Range seeking)
const audioUrl = `${BASE}/api/play?url=${encodeURIComponent(track.url)}&format=ba&sort=ext:m4a,abr`

// 3. Load Up Next queue & synced LRC lyrics
const related = await (await fetch(`${BASE}/api/related?url=${track.id}&limit=10`)).json()
const lyrics = await (await fetch(`${BASE}/api/lyrics?url=${track.url}&lang=en&format=lrc`)).json()
```

## Android (Kotlin + Media3 / ExoPlayer)

```kotlin
val playUrl = "http://10.0.2.2:8080/api/play?url=" +
    URLEncoder.encode(trackUrl, "UTF-8") +
    "&format=ba&sort=ext:m4a,abr"

val mediaItem = MediaItem.fromUri(playUrl)
exoPlayer.setMediaItem(mediaItem)
exoPlayer.prepare()
exoPlayer.play()
```

## Flutter (Dart + `just_audio`)

```dart
final playUrl = Uri.http('127.0.0.1:8080', '/api/play', {
  'url': trackUrl,
  'format': 'ba',
  'sort': 'ext:m4a,abr',
});
await player.setUrl(playUrl.toString());
player.play();
```
