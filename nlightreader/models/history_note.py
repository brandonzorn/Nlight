from models.chapter_model import Chapter
from models.episode_model import Episode
from models.manga_model import Manga


class BaseHistoryNote:
    def __init__(self, is_completed: bool) -> None:
        self.is_completed = is_completed

    def get_name(self) -> str:
        raise NotImplementedError

    def to_dict(self) -> dict:
        raise NotImplementedError


class MangaHistoryNote(BaseHistoryNote):
    def __init__(
        self,
        chapter: Chapter,
        manga: Manga,
        is_completed: bool,
    ) -> None:
        super().__init__(is_completed)
        self.chapter = chapter
        self.manga = manga

    def get_name(self) -> str:
        return f"{self.manga.get_name()[:24]}: {self.chapter.get_name()[:24]}"

    def to_dict(self) -> dict:
        return {
            "manga_id": self.manga.id,
            "chapter_id": self.chapter.id,
            "is_completed": self.is_completed,
        }


class AnimeHistoryNote(BaseHistoryNote):
    def __init__(
        self,
        episode: Episode,
        anime: Manga,
        is_completed: bool,
    ) -> None:
        super().__init__(is_completed)
        self.episode = episode
        self.anime = anime

    def get_name(self) -> str:
        return f"{self.anime.get_name()[:24]}: {self.episode.get_name()[:24]}"

    def to_dict(self) -> dict:
        return {
            "manga_id": self.anime.id,
            "chapter_id": self.episode.id,
            "is_completed": self.is_completed,
        }


__all__ = ["AnimeHistoryNote", "MangaHistoryNote"]
