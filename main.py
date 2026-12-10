"""遅刻の言い訳を、ナビの寄り道譚として語り直す一文のプログラム。

このエントリーは make.fun のバウンティ
「Funniest One-Line Excuse for Being Late」に向けたもので、
200文字以内の一文で、遅刻の言い訳の面白さを競う。

発想の芯は「道に迷ったのではない、案内されたのだ」という
責任転嫁である。GPS が工事を三つ、パレードを一つ、そして
語り手自身の判断ミスまで経由地に組み込んでしまったため、
遅刻は個人の失敗ではなく、最適化された遠回りの結果になる。

さらに締めで、謝ったのはパレードだけだと明かすことで、
機械も本人も謝らないのに、通りすがりの祝祭だけが律儀だった
という小さな逆転を置く。言い訳の図々しさと、その律儀さの
対比が一文の笑いどころである。

このプログラムは一文を保持し、経由地が工事・パレード・
自己判断の三点であることと、謝罪の主がパレードであることを
確かめてから /output/entry.txt へ書き出す。
"""

from pathlib import Path

ENTRY = (
    "Sorry I'm late — my GPS rerouted me through three roadworks, "
    "a parade, and my own bad decisions, and only the parade apologised."
)


def detour_stops(text: str) -> tuple[str, str, str]:
    """GPS が組み込んだ三つの経由地を、文中の順序どおりに取り出す。

    単なる部分文字列の有無ではなく、through の後ろから
    and の前までを読み、三つの経由地が工事、行進、自己判断の
    順で並んでいることを順序つきの組として返す。順番が崩れた
    文は、遠回りが積み上がっていく笑いの流れを失うため別物だ。
    """
    lowered = text.lower()
    start = lowered.index("through ") + len("through ")
    end = lowered.index(", and only")
    stops = [part.strip() for part in lowered[start:end].split(", ")]
    # Oxford comma で連結された最後の要素の先頭の and を外す
    stops[-1] = stops[-1].removeprefix("and ")
    return tuple(stops)  # type: ignore[return-value]


def apology_is_outsourced(text: str) -> bool:
    """謝罪の主が語り手でも GPS でもなく、通りすがりの祝祭に寄っているかを見る。

    この一文では、遅れた本人も案内した機械も一言も詫びず、
    巻き込まれただけのパレードだけが謝る。その「詫びの外注」
    こそが言い訳の図々しさを際立たせるため、主語の位置を
    独立した判定として切り出しておく。
    """
    lowered = text.lower()
    return "only the parade apologised" in lowered and "i apologise" not in lowered


def only_the_parade_apologised(text: str) -> bool:
    """謝ったのがパレードだけ――という締めの逆転が保たれているかを見る。"""
    return text.rstrip(".").endswith("only the parade apologised")


def main() -> None:
    assert detour_stops(ENTRY) == (
        "three roadworks",
        "a parade",
        "my own bad decisions",
    ), "the detour must stack roadworks, parade and bad decisions in order"
    assert ENTRY.startswith("Sorry I'm late"), "the apology must open the line"
    assert only_the_parade_apologised(ENTRY), "only the parade may apologise at the close"
    assert apology_is_outsourced(ENTRY), "the apology must be outsourced to the parade"
    assert "\n" not in ENTRY, "bounty gate: one line only"
    assert len(ENTRY) <= 200, "bounty gate: at most 200 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
