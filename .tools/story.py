"""「HIDEN を作った想い」の文。作者の文なので、言い回しを変えない・体験を作り足さない。

NOTE: 日本語は、アプリの設定「HIDEN を作った想い」と同じ文にそろえる。1つの組（リスト）が1つの段落。
      英語は、前の版の日本語（「秘伝」の武術のたとえ）をもとにした文（2026-12-31 ユーザー決定）。
"""
JA_TITLE = "HIDEN を作った想い"
JA = [
    ["「秘伝」", "英語の hidden（隠された）とも音が近く、言語を問わずこのアプリ名にしています。"],
    ["一子相伝の武術のように、料理にも各ご家庭の、一子相伝の奥義があるかもしれません。",
     "塩をもうひとつまみ、砂糖は少し控えめに。作る人だけが知っている加減があります。"],
    ["また、昔よく使っていた本。いつもお世話になっていたけれど、今はもうなくなってしまったブログや Web サイト。",
     "元の場所からなくなっても、ここにあり続ける限り、何度でも見返せます。"],
    ["本にたくさん貼ったふせんも、コツとして書き添えたり、手順に組み込んだり、思いのまま。",
     "そうして作るたびの気づきをつぎたしていけば、わが家の味になります。"],
    ["秘伝のタレのように育てた味を、家族で受け継ぎ、伝えていけるように。", "そんな想いで、このアプリを作りました。"],
]
EN_TITLE = "Why I made HIDEN"
EN = [
    ["<i>Hiden</i> (秘伝) is Japanese for a secret handed down with care.",
     "It sounds close to the English word “hidden,” and the meaning is not far off, either."],
    ["In the martial arts, some innermost techniques were passed from parent to just one child.",
     "Family recipes are a little like that.",
     "One more pinch of salt. A little less sugar. Only the person cooking knows just how much."],
    ["The cookbook you used to open all the time.", "The blogs and websites you always counted on, now gone.",
     "Even if the original disappears, as long as the recipe is here, you can come back to it."],
    ["All those sticky notes in your cookbooks have a place here, too.", "Add them as tips, or work them into the steps, any way you like.",
     "Keep adding what you notice each time you cook, and it becomes your family’s own taste."],
    ["Like a secret sauce, topped up over the years, may that taste be passed on in your family.", "That is why I made this app."],
]


def paragraphs(groups):
    return "".join(f'<div class="verse">{"".join(f"<p>{line}</p>" for line in group)}</div>\n' for group in groups)
