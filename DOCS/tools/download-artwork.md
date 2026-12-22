# Download Artwork

Download library artwork and actor images to the filesystem.

[← Back to Index](../index.md)

## Context Menu

Right-click a movie, TV show, episode, or season and select **Download Artwork** to download all artwork for that item to local files.

**What gets downloaded:**
- All artwork stored in Kodi's library (poster, fanart, banner, etc.)
- Actor images to the `.actors` folder (movies and TV shows), unless **Include Actor Images** is off

**TV Shows:** Downloads artwork for the show, all seasons, and all episodes.

**Actor Images:** Downloaded to a `.actors` folder next to the media file:
- Movies: `.actors` folder in the movie's directory
- TV Shows: `.actors` folder in the show's root directory

Actor filenames follow Kodi's convention (e.g., `Tom_Hanks.jpg`).

## Tools Menu

Access via **Tools > Download Artwork** for bulk operations.

### Download Artwork

Download all library artwork to filesystem files. Actor images are not included; those download from the context menu only.

| Scope | Description |
|-------|-------------|
| All | All media types |
| Movies | Movies only |
| TV Shows | TV shows with seasons and episodes |
| Music | Music videos |

### View Reports

View results from the last download operation.

## Settings

| Setting | Description |
|---------|-------------|
| When File Already Exists | Skip or overwrite existing files |
| Use Movie Filename Prefix | `Movie-poster.jpg` vs `poster.jpg` |
| Use Music Video Filename Prefix | `Video-poster.jpg` vs `poster.jpg` |
| Include Actor Images | Download actor images with a movie or TV show from the context menu (enabled by default) |
| Include TV Episode Guest Stars | Download guest stars from all episodes (disabled by default) |
| Include Episode Thumbnails | Download episode thumbnails during bulk operations (disabled by default) |

### Changing a filename prefix

The prefix settings only decide how *new* files are named; they don't rename what's already on disk. Flipping one is affected by **When File Already Exists**:

- **Skip:** existing artwork keeps its current filename. Kodi reads both `Movie-poster.jpg` and `poster.jpg`, so the art still shows and nothing is re-downloaded.
- **Overwrite:** artwork is saved under the new name and the old file is removed, migrating the whole library to the new convention.

## Single Item Download (RunScript)

Download artwork for one library item:

```xml
RunScript(script.skin.info.service,action=download_artwork,dbid=$INFO[ListItem.DBID],dbtype=$INFO[ListItem.DBType])
```

**Parameters:**

| Parameter | Required | Description |
|-----------|----------|-------------|
| `dbid` | Yes | Database ID of the item |
| `dbtype` | Yes | `movie`, `tvshow`, `episode`, `season`, `set`, `musicvideo`, `artist` or `album` |

This is the same operation as the **Download Artwork** context menu item, so TV shows still pull in seasons and episodes.

```xml
<control type="button" id="1">
    <label>Download Artwork</label>
    <onclick>RunScript(script.skin.info.service,action=download_artwork,dbid=$INFO[ListItem.DBID],dbtype=$INFO[ListItem.DBType])</onclick>
</control>
```

## Notes

- Actor images come from TMDB at full resolution, or from the thumbnail in Kodi's library when TMDB has none
- An actor with no image on TMDB or in the library is skipped
- Each movie folder and TV show gets its own copy; a name repeated within one TV show downloads once

---

[↑ Top](#download-artwork) · [Index](../index.md)
