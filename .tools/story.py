"""「HIDEN を作った想い」の文。作者の文なので、言い回しを変えない・体験を作り足さない。

NOTE: 日本語は、アプリの設定「HIDEN を作った想い」と同じ文にそろえる。1つの組（リスト）が1つの段落。
      英語は直訳ではない。言いたいこと → 理由 → 具体例 → 結び の順でつなげた文（2026-12-31 ユーザーの希望）。
      直したら、アプリの訳（HIDEN の Localizable.xcstrings）も同じ文にする。
"""
JA_TITLE = "HIDEN を作った想い"
JA = [
    ["わが家の味を、残して、育てて、伝えていけるように。そんな想いで、HIDEN を作りました。",
     "名前は「秘伝」から。英語の hidden（隠された）とも音が近く、言語を問わずこのアプリ名にしています。"],
    ["一子相伝の武術のように、料理にも、各ご家庭の奥義があるかもしれません。",
     "塩をもうひとつまみ、砂糖は少し控えめに。作る人だけが知っている加減があります。"],
    ["けれど、そうした味は、思いのほか簡単に失われてしまいます。",
     "昔よく使っていた本。いつもお世話になっていたのに、今はもうなくなってしまったブログや Web サイト。",
     "HIDEN に残しておけば、元の場所からなくなっても、何度でも見返せます。"],
    ["そして、残すだけではありません。",
     "本にたくさん貼ったふせんのように、コツを書き添えたり、手順に組み込んだり、思いのまま。",
     "作るたびの気づきをつぎたしていけば、少しずつ、わが家の味になっていきます。"],
    ["つぎたしながら味を深めていく、秘伝のタレのように。",
     "育てた味が、大切な家族へ受け継がれていきますように。そのために、HIDEN を作りました。"],
]
EN_TITLE = "Why I made HIDEN"
EN = [
    ["I made HIDEN so that the taste of home can be kept, made better, and passed on.",
     "The name is Japanese: <i>hiden</i> (秘伝), a secret handed down from one generation to the next.",
     "It also happens to sound like “hidden,” which suits it well."],
    ["Every home kitchen has a secret like that.",
     "In Japan’s old martial arts, the deepest techniques were sometimes passed to a single child.",
     "Family cooking is much the same: one more pinch of salt, a little less sugar.",
     "Only the person at the stove knows just how much."],
    ["But secrets like these are easily lost.",
     "The cookbook you once opened every week is put away, and the blog you relied on quietly disappears.",
     "HIDEN keeps the recipe itself, so you can come back to it long after the original is gone."],
    ["And keeping a recipe is only the beginning.",
     "Just as you fill a favorite cookbook with sticky notes, you can add tips or rework the steps.",
     "Each time you cook, you add what you noticed, and little by little the recipe becomes your own."],
    ["It is how a treasured sauce is made in Japan: topped up year after year, its flavor ever deeper.",
     "I hope your recipes grow the same way, and reach the people you love.", "That is why I made HIDEN."],
]


def paragraphs(groups):
    return "".join(f'<div class="verse">{"".join(f"<p>{line}</p>" for line in group)}</div>\n' for group in groups)
