from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils.text import slugify

CYRILLIC_TRANSLIT = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "yo",
    "ж": "zh", "з": "z", "и": "i", "й": "y", "к": "k", "л": "l", "м": "m",
    "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
    "ф": "f", "х": "kh", "ц": "ts", "ч": "ch", "ш": "sh", "щ": "shch",
    "ъ": "", "ы": "y", "ь": "", "э": "e", "ю": "yu", "я": "ya",
}


def transliterate_ru(text):
    return "".join(CYRILLIC_TRANSLIT.get(ch, ch) for ch in text.lower())


class Post(models.Model):
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="posts",
        verbose_name="Автор",
        null=True,
        blank=True,
    )
    title = models.CharField("Заголовок", max_length=200)
    slug = models.SlugField(
        "Slug",
        max_length=200,
        unique=True,
        blank=True,
        null=True,
        unique_for_date="created_at",
    )
    body = models.TextField("Текст")
    created_at = models.DateTimeField("Создано", auto_now_add=True)
    updated_at = models.DateTimeField("Обновлено", auto_now=True)
    is_published = models.BooleanField("Опубликовано", default=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(transliterate_ru(self.title)) or "post"
            base_slug = base_slug[:190]
            slug = base_slug
            counter = 1
            while Post.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        if not self.slug or not self.created_at:
            self.save()
        return reverse(
            "blog:post_detail",
            args=[
                self.created_at.year,
                self.created_at.month,
                self.created_at.day,
                self.slug,
            ],
        )

    def get_edit_url(self):
        if not self.slug or not self.created_at:
            self.save()
        return reverse(
            "blog:post_edit",
            kwargs={
                "year": self.created_at.year,
                "month": self.created_at.month,
                "day": self.created_at.day,
                "slug": self.slug,
            },
        )

    def get_delete_url(self):
        if not self.slug or not self.created_at:
            self.save()
        return reverse(
            "blog:post_delete",
            kwargs={
                "year": self.created_at.year,
                "month": self.created_at.month,
                "day": self.created_at.day,
                "slug": self.slug,
            },
        )

    def __str__(self):
        return self.title

class Comment(models.Model):
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name="comments",
        verbose_name="Пост",
    )
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="comments",
        verbose_name="Автор",
        null=True,
        blank=True,
    )
    text = models.TextField("Текст комментария")
    created_at = models.DateTimeField("Создано", auto_now_add=True)
    
    def __str__(self):
        return f"Комментарий от {self.author}"