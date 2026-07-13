from typing import Any, Collection, Iterator


def print_progress_bar_manual(
    iteration: int,
    total: int,
    prefix: str = "Progress",
    suffix: str = "Complete",
    decimals: int = 1,
    length: int = 100,
    fill: str = "█",
    printEnd: str = "\r",
) -> None:
    """Call in a loop to create terminal progress bar

    Parameters
    ----------
    iteration : int
        current iteration
    total : int
        amount of total iterations
    prefix : str, optional
        prefix of progress bar string, by default "Progress"
    suffix : str, optional
        suffix of progress bar string, by default "Complete"
    decimals : int, optional
        positive number of decimals in percent complete, by default 1
    length : int, optional
        character length of bar, by default 100
    fill : str, optional
        bar fill character, by default "█"
    printEnd : str, optional
        end character (e.g. "\r", "\r\n"), by default "\r"
    """

    percent_val = 100.0 * (iteration / float(total))
    percent = f"{percent_val:.{decimals}f}"
    filledLength = int(length * iteration // total)
    bar = fill * filledLength + "-" * (length - filledLength)
    print(f"\r{prefix} |{bar}| {percent}% {suffix}", end=printEnd)
    # Print New Line on Complete
    if iteration == total:
        print()


def progress_bar(
    iterable: Collection[Any],
    prefix: str = "Progress",
    suffix: str = "Complete",
    decimals: int = 1,
    length: int = 100,
    fill: str = "█",
    printEnd: str = "\r",
) -> Iterator[Any]:
    """Wraps an iterable with a progress bar display in the terminal.

    Parameters
    ----------
    iterable : Collection[Any]
        The iterable to wrap with a progress bar.
    prefix : str, optional
        prefix of progress bar string, by default "Progress"
    suffix : str, optional
        suffix of progress bar string, by default "Complete"
    decimals : int, optional
        positive number of decimals in percent complete, by default 1
    length : int, optional
        character length of bar, by default 100
    fill : str, optional
        bar fill character, by default "█"
    printEnd : str, optional
        end character (e.g. "\r", "\r\n"), by default "\r"

    Yields
    ------
    Iterator[Any]
        The items from the original iterable, while displaying a progress bar in the terminal.
    """

    total = len(iterable)
    if total == 0:
        return None

    print_progress_bar_manual(
        iteration=0,
        total=total,
        prefix=prefix,
        suffix=suffix,
        decimals=decimals,
        length=length,
        fill=fill,
        printEnd=printEnd,
    )

    # Update Progress Bar
    for i, item in enumerate(iterable):
        yield item
        print_progress_bar_manual(
            iteration=(i + 1),
            total=total,
            prefix=prefix,
            suffix=suffix,
            decimals=decimals,
            length=length,
            fill=fill,
            printEnd=printEnd,
        )
