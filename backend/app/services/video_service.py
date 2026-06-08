from __future__ import annotations

from typing import Any, Dict, Optional

from yt_dlp import YoutubeDL
from yt_dlp.utils import DownloadError


class VideoService:
    def extract_direct_url(self, source_url: str) -> str:
        ydl_opts = {
            "quiet": True,
            "no_warnings": True,
            "skip_download": True,
            # Prefer progressive mp4 when available for HTML5 playback
            "format": "best[ext=mp4]/best",
        }

        try:
            with YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(source_url, download=False)
        except DownloadError as exc:
            message = str(exc)
            if "Unsupported URL" in message or "Invalid URL" in message:
                raise ValueError("Invalid or unsupported URL") from exc
            raise RuntimeError("Video extraction failed") from exc

        if not info:
            raise RuntimeError("No video info returned")

        # Handle playlists by selecting the first entry
        if isinstance(info, dict) and info.get("entries"):
            entries = [e for e in info["entries"] if e]
            if not entries:
                raise RuntimeError("Playlist contains no entries")
            info = entries[0]

        direct_url = _select_direct_url(info)
        if not direct_url:
            raise RuntimeError("Unable to determine a direct video URL")

        return direct_url


def _select_direct_url(info: Dict[str, Any]) -> Optional[str]:
    # If yt-dlp already provided a direct URL for the chosen format, use it.
    if info.get("url"):
        return info["url"]

    formats = info.get("formats") or []

    def score(fmt: Dict[str, Any]) -> tuple:
        return (fmt.get("height") or 0, fmt.get("tbr") or 0)

    progressive = [
        f
        for f in formats
        if f.get("url") and f.get("vcodec") != "none" and f.get("acodec") != "none"
    ]
    if progressive:
        return max(progressive, key=score)["url"]

    any_format = [f for f in formats if f.get("url")]
    if any_format:
        return max(any_format, key=score)["url"]

    requested = info.get("requested_formats") or []
    for fmt in requested:
        if fmt.get("url"):
            return fmt["url"]

    return None
