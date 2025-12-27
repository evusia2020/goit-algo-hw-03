import argparse
import shutil
from pathlib import Path


def copy_and_sort(src_dir: Path, dst_dir: Path) -> None:
    try:
        for item in src_dir.iterdir():
            if item.is_dir():
                #Рекурсивний виклик для піддиректорій
                copy_and_sort(item, dst_dir)

            elif item.is_file():
                #Визначаємо розширення файлу
                ext = item.suffix.lower().lstrip(".")
                if not ext:
                    ext = "no_extension"

                #Cтворюємо піддиректорію за розширенням
                target_dir = dst_dir / ext
                target_dir.mkdir(parents=True, exist_ok=True)

                #Копіюємо файл
                shutil.copy2(item, target_dir / item.name)

    except PermissionError:
        print(f"Немає доступу до: {src_dir}")
    except FileNotFoundError:
        print(f"Директорію не знайдено: {src_dir}")
    except Exception as e:
        print(f"Помилка при обробці {src_dir}: {e}")


def main():
    parser = argparse.ArgumentParser(
        description="Рекурсивне копіювання та сортування файлів за розширенням"
    )
    parser.add_argument("source", help="Шлях до вихідної директорії")
    parser.add_argument(
        "destination",
        nargs="?",
        default="dist",
        help="Шлях до директорії призначення (за замовчуванням: dist)"
    )

    args = parser.parse_args()

    source_dir = Path(args.source)
    destination_dir = Path(args.destination)

    if not source_dir.exists() or not source_dir.is_dir():
        print("Вихідна директорія не існує або не є директорією")
        return

    destination_dir.mkdir(parents=True, exist_ok=True)

    copy_and_sort(source_dir, destination_dir)
    print("Копіювання та сортування завершено")


if __name__ == "__main__":
    main()