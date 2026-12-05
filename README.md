# Solanum themes

Themes for [Solanum](https://github.com/sacaarjain/Solanum), the terminal. Solanum's Extensions page lists them under **Themes**. Install one there and it shows up with your other themes, on both the Mac and Windows. A theme is the same file on both, so it looks the same.

## A theme

Each theme is a folder with a `theme.json` in Solanum's theme format, plus any pictures it uses:

```
my-theme/
  theme.json
  background.jpg   (optional: "background-image")
  icon.gif         (optional: "icon", a PNG, JPEG or GIF)
```

`theme.json` is what Solanum writes to its themes folder (`~/.config/solanum/themes` on the Mac, `%APPDATA%\Solanum\themes` on Windows), with pictures named relative to the folder:

```json
{
  "name": "My Theme",
  "author": "you",
  "description": "A line about it.",
  "background": "#0F2336", "background2": "#02060B", "foreground": "#E6F4FC",
  "accent": "#8ED8FF", "chrome": "#0A2C4C", "cursor": "#8ED8FF", "selection": "#8ED8FF4D",
  "ansi": ["#1B3046", "…16 colors…"],
  "background-image": "background.jpg", "background-image-blur": 20, "background-image-tint": 0.4,
  "icon": "icon.gif"
}
```

## Adding yours

In Solanum, open **Settings › Themes**, pick your theme and choose **Share Theme…**. That opens a pull request here, using GitHub's `gh` if you're signed in, or else a zip and this repository's upload page. An uploaded zip is unpacked into its folder for you. When it's merged, `index.json` is rebuilt and the theme is in everyone's marketplace.

You can also open a pull request by hand that adds a folder like the one above. Keep pictures under 5 MB, and only use pictures you're allowed to share.
