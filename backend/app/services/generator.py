"""原创儿童教育故事生成器。

每天定时生成积极向上、有教育意义的原创故事，写入本地 JSON 文件。
"""

from __future__ import annotations

import random
from datetime import date

from app.models.story import (
    Category,
    Story,
    StoryAttribution,
    StorySourceType,
)
from app.services import storage

# 每个分类的故事模板库：角色、场景、冲突、正面结局、寓意
STORY_TEMPLATES: dict[Category, list[dict]] = {
    Category.COURAGE: [
        {
            "title": "小松鼠的第一次跳树",
            "summary": "胆子小小的松鼠豆豆，终于鼓起勇气完成了第一次跳树。",
            "age_range": "4-8",
            "reading_minutes": 4,
            "tags": ["勇气", "尝试", "成长"],
            "moral": "害怕很正常，勇敢迈出第一步，你会发现自己比想象中更厉害。",
            "content": (
                "在阳光森林的最高处，住着一只叫豆豆的小松鼠。\n\n"
                "别的小松鼠都会从这棵树跳到那棵树，豆豆却总是抱着树干不敢动。"
                "“万一掉下去怎么办？”他心里常常这样想。\n\n"
                "有一天，妈妈要去远处采松果，说：“豆豆，你也来吧。"
                "从这根树枝跳过去，就能更快到那边。”\n\n"
                "豆豆看着树枝间的空隙，腿都软了。小鸟叽喳说："
                "“试一试嘛，我们第一次跳的时候也都怕过！”\n\n"
                "豆豆深吸一口气，数到三，纵身一跃——呼！他稳稳落在对面。"
                "风吹过他的毛，他忽然笑了：“原来跳过去没那么可怕！”\n\n"
                "从那天起，豆豆每天都会多跳一点点。森林对他来说，"
                "变成了一座可以探索的大游乐场。"
            ),
        },
        {
            "title": "害怕黑暗的小灯笼",
            "summary": "小灯笼害怕天黑，却在帮助别人时发现了自己的光。",
            "age_range": "4-7",
            "reading_minutes": 4,
            "tags": ["勇气", "自信", "帮助"],
            "moral": "帮助别人的时候，勇气会悄悄长出来。",
            "content": (
                "小镇上有一盏小小的灯笼，名字叫亮亮。一到晚上，"
                "亮亮就缩成一团：“外面太黑了，我不敢亮起来。”\n\n"
                "可是有一天夜里，一位老奶奶找不着回家的路。"
                "她轻轻摸了摸灯笼架：“亮亮，能帮帮我吗？”\n\n"
                "亮亮心里怦怦跳。他想躲起来，可又听见老奶奶轻轻叹气。"
                "于是他鼓起勇气，一点点亮了起来。\n\n"
                "金色的光铺在石板路上，老奶奶笑了：“谢谢你，小灯笼。”"
                "亮亮忽然发现：黑暗还在，但他不再那么害怕了。"
                "因为有光的地方，就有方向。\n\n"
                "从那以后，亮亮每到晚上都会温柔地亮着。"
                "孩子们说：“看，勇敢的小灯笼又来了！”"
            ),
        },
        {
            "title": "第一次上台的小刺猬",
            "summary": "小刺猬刺刺害怕大家的目光，却在台上找到了自己的声音。",
            "age_range": "5-9",
            "reading_minutes": 5,
            "tags": ["勇气", "表达", "自信"],
            "moral": "紧张时告诉自己：我可以慢慢来，勇气会跟着我一起上台。",
            "content": (
                "森林小学要举办“小小朗诵会”。老师请刺猬刺刺朗诵一首关于春天的诗。"
                "刺刺立刻把刺竖了起来：“那么多人看着我，我不行……”\n\n"
                "好朋友兔子朵朵说：“我们可以一起练习。你先对着树干念，再对着我念。”\n\n"
                "刺刺每天放学后都练一会儿。第一次对着树干，声音小得像蚊子；"
                "练到第五天，他已经能大声念完整首诗了。\n\n"
                "演出那天，刺刺腿还在抖。他看见台下朵朵冲他点点头，"
                "就深吸一口气，开始念。念着念着，他忘了害怕，只听见自己的声音"
                "和大家温柔的掌声。\n\n"
                "下台后，刺刺小声说：“原来我也可以。”"
                "老师摸了摸他的刺：“勇敢不是不害怕，是害怕也愿意试试。”"
            ),
        },
    ],
    Category.KINDNESS: [
        {
            "title": "分享饼干的小猫咪",
            "summary": "小猫咪把自己最爱的饼干分给了饿肚子的小鸟。",
            "age_range": "3-7",
            "reading_minutes": 3,
            "tags": ["善良", "分享", "关心"],
            "moral": "分享不会让快乐变少，反而会让快乐变成两份。",
            "content": (
                "阳光洒在窗台上，小猫咪咪抱着一袋香喷喷的鱼味饼干。"
                "这是她今天最期待的下午茶。\n\n"
                "忽然，窗外飞来一只小小的麻雀，翅膀有点湿，肚子咕咕叫。"
                "“你……饿了吗？”咪咪问。\n\n"
                "麻雀点点头，有点不好意思。咪咪看了看饼干，"
                "心里有点舍不得，可是看着麻雀湿漉漉的羽毛，她还是掰开一块："
                "“我们一起吃吧。”\n\n"
                "两个人坐在窗台上，晒着太阳，咔嚓咔嚓吃饼干。"
                "咪咪发现：饼干少了一半，快乐却多了一倍。\n\n"
                "傍晚，麻雀衔来一颗亮晶晶的小石子送给咪咪。"
                "“谢谢你今天的饼干。”咪咪把小石子放在枕头边，"
                "睡着时嘴角还带着笑。"
            ),
        },
        {
            "title": "雨天的小伞",
            "summary": "一把小伞在雨天里，把干爽分享给每一个需要的人。",
            "age_range": "4-8",
            "reading_minutes": 4,
            "tags": ["善良", "帮助", "温暖"],
            "moral": "善意像伞，撑开以后，很多人都能躲雨。",
            "content": (
                "下大雨了。小男孩安安撑着一把黄色小伞往家跑。"
                "路边，一只小狗缩在长椅下，毛全湿了。\n\n"
                "安安停住脚步。他蹲下来，把伞往小狗那边挪了挪："
                "“你也进来吧。”小狗轻轻舔了舔他的手。\n\n"
                "又走了一会儿，安安看见一位阿姨没有伞，抱着纸袋走得很快。"
                "安安喊：“阿姨，一起走吧！我的伞可以再挤挤。”\n\n"
                "到了路口，雨小了些。阿姨说：“谢谢你，小朋友。”"
                "小狗也汪汪叫。安安的裤脚湿了一点，心里却暖暖的。\n\n"
                "妈妈开门看见他说：“你的伞今天做了好几件好事呀。”"
                "安安笑着说：“伞本来就是用来遮雨的，多遮几个人更好。”"
            ),
        },
    ],
    Category.HONESTY: [
        {
            "title": "打碎花瓶的小熊",
            "summary": "小熊不小心打碎了花瓶，鼓起勇气告诉了妈妈真话。",
            "age_range": "4-8",
            "reading_minutes": 4,
            "tags": ["诚实", "勇气", "信任"],
            "moral": "说真话可能一时紧张，但诚实会让信任长得更牢。",
            "content": (
                "小熊布布在客厅里追皮球，一不小心撞到桌子，"
                "妈妈最喜欢的蓝花瓶“啪”地碎了一地。\n\n"
                "布布吓得想躲进衣柜。他想：“要不说是风吹倒的？”"
                "可是心里像压了一块石头，怎么也轻松不起来。\n\n"
                "妈妈回来后，布布低着头说：“妈妈，花瓶是我不小心打碎的。"
                "对不起。”眼泪都快掉下来了。\n\n"
                "妈妈蹲下来抱住他：“谢谢你告诉我真话。"
                "花瓶碎了可以难过，但你诚实，妈妈更开心。”\n\n"
                "他们一起把碎片收好。布布心里的石头不见了。"
                "那天晚上，他睡得特别香，因为诚实让他轻松了。"
            ),
        },
        {
            "title": "考试卷上的小橡皮",
            "summary": "小狐狸差点抄同桌答案，却选择了自己认真做完。",
            "age_range": "6-10",
            "reading_minutes": 5,
            "tags": ["诚实", "学习", "自尊"],
            "moral": "真实的成绩，才是真正属于自己的进步。",
            "content": (
                "语文课随堂小测，狐狸阿狸有一道题不会做。"
                "他偷偷瞄了一眼旁边兔子的卷子，答案好像就在眼前。\n\n"
                "铅笔停在空中。阿狸忽然想起老师说过："
                "“考试是在问你自己学会了多少。”\n\n"
                "他把头转回来，认真读题，慢慢写出自己的想法。"
                "交卷时那题只写了一半，但他心里踏实。\n\n"
                "第二天发卷，阿狸那题没得满分。老师却在旁边写："
                "“诚实作答，继续加油！”\n\n"
                "阿狸把卷子夹进本子里。他知道：抄来的一百分会飞走，"
                "自己学会的知识才会留下。"
            ),
        },
    ],
    Category.FRIENDSHIP: [
        {
            "title": "不一样的好朋友",
            "summary": "乌龟慢慢走，兔子快快跑，他们却成了最好的搭档。",
            "age_range": "4-8",
            "reading_minutes": 4,
            "tags": ["友谊", "接纳", "合作"],
            "moral": "好朋友不必一模一样，互相欣赏才最珍贵。",
            "content": (
                "兔子快快总爱奔跑，乌龟慢慢总爱散步。"
                "一开始，他们谁也不理解谁。\n\n"
                "“你太慢了！”快快说。“你太急了！”慢慢说。\n\n"
                "有一天，森林迷路了方向标。快快跑得快，却看不清小路牌；"
                "慢慢走得稳，把每一块石头都记得清清楚楚。"
                "他们决定一起找回家的路。\n\n"
                "快快负责探路，慢慢负责记住转弯。"
                "一个快，一个稳，很快就回到了家。\n\n"
                "快快说：“还好有你。”慢慢说：“也还好有你。”"
                "从此，他们每天放学后都一起玩——有时快跑，有时慢走，"
                "都是快乐。"
            ),
        },
        {
            "title": "给朋友的道歉信",
            "summary": "小鹿因为一句气话伤了朋友，学会了认真道歉。",
            "age_range": "5-9",
            "reading_minutes": 4,
            "tags": ["友谊", "道歉", "沟通"],
            "moral": "真正的朋友会吵架，也会好好和好。",
            "content": (
                "小鹿灵灵和松鼠果果为了谁先玩秋千吵了起来。"
                "灵灵脱口而出：“我不想和你玩了！”果果哭着跑开了。\n\n"
                "下午，灵灵坐在秋千上，一点也不开心。"
                "秋千空空的，风也空空的。她忽然很想果果。\n\n"
                "灵灵找来一张纸，歪歪扭扭写：“对不起，我不该说气话。"
                "你是我最好的朋友。我们还能一起玩吗？”\n\n"
                "果果读完信，眼睛红红的，却笑了。"
                "“下次我们轮流玩，好不好？”\n\n"
                "两个好朋友又坐上了秋千。笑声重新飞到树梢上。"
            ),
        },
    ],
    Category.DILIGENCE: [
        {
            "title": "每天练习的小青蛙",
            "summary": "小青蛙想学会跳远，靠的不是一次猛跳，而是每天一点点。",
            "age_range": "4-8",
            "reading_minutes": 4,
            "tags": ["勤奋", "坚持", "目标"],
            "moral": "每天进步一点点，再大的目标也会慢慢靠近。",
            "content": (
                "池塘边的小青蛙跳跳梦想参加森林跳远比赛。"
                "可他第一次只跳了小小一步，差得远。\n\n"
                "爷爷说：“别着急，每天多跳一根草的距离就行。”\n\n"
                "跳跳照做了。第一天多跳一点点，第二天又多一点点。"
                "有时候下雨，他也会在屋檐下练腿力。\n\n"
                "一个月后，比赛开始了。跳跳纵身一跃，"
                "居然跳过了小溪！大家欢呼起来。\n\n"
                "跳跳摸摸自己的腿：“原来厉害不是突然出现的，"
                "是一天一天练出来的。”"
            ),
        },
        {
            "title": "不会放弃的蜡笔画",
            "summary": "小女孩画不好彩虹，却用坚持画完了自己最满意的一幅。",
            "age_range": "5-9",
            "reading_minutes": 4,
            "tags": ["勤奋", "艺术", "坚持"],
            "moral": "不会不可怕，不愿意再试才可惜。",
            "content": (
                "米米想画一道漂亮的彩虹。第一次，颜色糊成一团；"
                "第二次，弧线歪歪扭扭。她差点把画纸揉掉。\n\n"
                "爸爸说：“画家也要画很多次。我们再试一次，好不好？”\n\n"
                "米米深呼吸，先画淡淡的线，再一层层涂颜色。"
                "红、橙、黄、绿、蓝……她画得很慢，但很专心。\n\n"
                "第三幅画完成时，阳光正好照在桌上。"
                "那道彩虹虽然不完美，却亮晶晶的。\n\n"
                "米米把它贴在墙上：“这是我努力过的彩虹。”"
            ),
        },
    ],
    Category.NATURE: [
        {
            "title": "把垃圾带回家的小螃蟹",
            "summary": "海滩上的小螃蟹发现塑料瓶不是贝壳，决定保护自己的家。",
            "age_range": "4-9",
            "reading_minutes": 4,
            "tags": ["环保", "自然", "责任"],
            "moral": "保护自然，从把自己产生的垃圾带走开始。",
            "content": (
                "退潮后的沙滩上，小螃蟹壳壳最喜欢收集漂亮的贝壳。"
                "今天他发现了一个亮亮的“贝壳”，拿起来却很轻——是塑料瓶。\n\n"
                "海鸥阿姨说：“那不是贝壳。塑料留在海里，小鱼会受伤。”\n\n"
                "壳壳把塑料瓶夹回岸边的回收箱。一路上，他又捡起塑料袋和吸管。"
                "爪子有点酸，心里却很踏实。\n\n"
                "傍晚，海水清清亮亮。小鱼在珊瑚边跳舞。"
                "壳壳挥舞钳子：“今天海滩更干净啦！”\n\n"
                "从那以后，每次散步，壳壳都会多看一眼脚下——"
                "因为大海是大家的家。"
            ),
        },
        {
            "title": "种下一棵小树的孩子",
            "summary": "一个孩子坚持给小树浇水，看着它慢慢长成绿荫。",
            "age_range": "5-10",
            "reading_minutes": 5,
            "tags": ["环保", "耐心", "成长"],
            "moral": "爱护自然需要耐心，今天种下的小树，明天会回报绿荫。",
            "content": (
                "春天，童童和爸爸在院子里种下一棵小小的树苗。"
                "它细细的，风一吹就摇。\n\n"
                "童童问：“它什么时候能长高？”爸爸说："
                "“每天给它浇一点水，跟它说说话，它就知道你在等它。”\n\n"
                "夏天，童童不忘浇水；秋天，他帮小树挡落叶；"
                "冬天，他给树根盖上厚厚的落叶被。\n\n"
                "第二年春天，小树抽出新芽，比童童的手还高。"
                "小鸟飞来停在枝头。童童高兴地喊：“你长大了！”\n\n"
                "爸爸笑着说：“你也一起长大了——学会了温柔地照顾一个生命。”"
            ),
        },
    ],
    Category.SCIENCE: [
        {
            "title": "为什么影子会变长",
            "summary": "好奇的小朋友用实验发现了影子和太阳的秘密。",
            "age_range": "6-10",
            "reading_minutes": 5,
            "tags": ["科学", "观察", "好奇"],
            "moral": "多问一个为什么，世界就会多打开一扇窗。",
            "content": (
                "早上，乐乐发现自己的影子短短的；傍晚，影子变得长长的。"
                "“影子为什么会变？”他问妈妈。\n\n"
                "妈妈递给他一支铅笔和手电筒：“我们做个小实验。”\n\n"
                "手电筒从正上方照下来，铅笔影子很短；"
                "手电筒斜斜地照，影子就变长了。"
                "乐乐眼睛亮了：“太阳早上和傍晚位置不一样，影子就会变！”\n\n"
                "第二天，他把发现画成了图，带到学校分享。"
                "同学们一起在操场上记录影子。\n\n"
                "老师说：“科学就从提问和动手开始。”"
                "乐乐把笔记本取名叫《小小发现本》。"
            ),
        },
        {
            "title": "沉下去还是浮起来",
            "summary": "姐弟俩用橙子做实验，发现“空心”也能浮在水面。",
            "age_range": "5-10",
            "reading_minutes": 5,
            "tags": ["科学", "实验", "思考"],
            "moral": "动手试一试，答案常常比猜测更有趣。",
            "content": (
                "洗澡时，弟弟把玩具船放进水里，它浮着；"
                "又放进一块小石头，它沉了。姐姐说：“我们再试试橙子！”\n\n"
                "整颗橙子放进盆里——浮着！剥了皮再放——沉下去了！"
                "弟弟惊讶：“皮为什么这么重要？”\n\n"
                "姐姐查了科普书：“橙皮里有很多小气泡，像穿了救生衣。”\n\n"
                "他们又试了苹果、瓶盖和勺子，把结果记在表格里。"
                "爸爸路过夸他们：“你们已经在做真正的科学观察了。”\n\n"
                "那天夜里，弟弟睡着前还在想："
                "“明天再试香蕉皮，好不好？”"
            ),
        },
    ],
    Category.GRATITUDE: [
        {
            "title": "谢谢你，早餐",
            "summary": "小朋友第一次认真感谢为自己准备早餐的家人。",
            "age_range": "3-7",
            "reading_minutes": 3,
            "tags": ["感恩", "家庭", "礼貌"],
            "moral": "一句谢谢，能让爱你的人心里暖洋洋。",
            "content": (
                "每天早上，桌上都有热粥、鸡蛋和小小的水果盘。"
                "圆圆总是低头吃得很快，然后去穿衣服。\n\n"
                "这天，奶奶的手好像比平时慢一点。"
                "圆圆忽然看见奶奶额头上细细的汗。\n\n"
                "他停下筷子，认真说：“奶奶，谢谢你做的早餐。"
                "真好吃。”奶奶笑得眼睛弯弯的：“圆圆会说谢谢了，奶奶真开心。”\n\n"
                "上学路上，圆圆觉得粥更香了。"
                "他决定以后每天都把谢谢说出来——"
                "因为爱不说出来，别人也可能听不见。"
            ),
        },
        {
            "title": "给邮递员的一幅画",
            "summary": "孩子用画感谢每天准时送来信件的邮递员叔叔。",
            "age_range": "4-8",
            "reading_minutes": 4,
            "tags": ["感恩", "社区", "尊重"],
            "moral": "身边默默工作的人，同样值得一声感谢。",
            "content": (
                "每天上午，绿制服的邮递员叔叔都会把信件轻轻放进信箱。"
                "雨天也不例外。\n\n"
                "小杰想：叔叔每天走好远的路，一定很辛苦。"
                "于是他画了一幅画：太阳、小路，还有笑眯眯的邮递员。"
                "画下面写着：“谢谢您！”\n\n"
                "第二天，小杰把画贴在信箱上。邮递员叔叔看见后，"
                "愣了一下，然后深深鞠躬：“谢谢你，小朋友。”\n\n"
                "那天整个街区都好像更明亮了。"
                "小杰明白：感谢不用很大声，真心就很有力量。"
            ),
        },
    ],
    Category.RESPONSIBILITY: [
        {
            "title": "负责喂鱼的小男孩",
            "summary": "乐乐答应照顾鱼缸，学会了说到做到。",
            "age_range": "5-9",
            "reading_minutes": 4,
            "tags": ["责任", "承诺", "照顾"],
            "moral": "答应别人的事，就要认真完成。",
            "content": (
                "家里迎来两条小金鱼。妈妈说：“乐乐，你能负责每天喂一次吗？”"
                "乐乐拍胸脯：“没问题！”\n\n"
                "第一天很新鲜，第二天也记得。到了周五，乐乐玩得忘了时间。"
                "睡觉前忽然想起：鱼还没喂！\n\n"
                "他立刻起床，轻轻撒下鱼食。鱼儿游上来，嘴巴一张一合。"
                "乐乐摸摸鱼缸：“对不起，以后不会忘了。”\n\n"
                "他在日历上画小鱼标记。从那以后，喂鱼成了他睡前的固定任务。"
                "妈妈说：“这就是责任——事情在你心里有位置。”"
            ),
        },
        {
            "title": "值日生的扫帚",
            "summary": "轮到值日那天，小女孩坚持把教室打扫干净才离开。",
            "age_range": "6-10",
            "reading_minutes": 4,
            "tags": ["责任", "集体", "坚持"],
            "moral": "集体的事，每个人做好自己那一份，班级就会更美好。",
            "content": (
                "今天轮到萱萱当值日生。放学铃响了，同学们都走了，"
                "黑板还留着粉笔灰，地面还有纸屑。\n\n"
                "好朋友喊：“走吧，明天早上来再扫也行！”"
                "萱萱摇摇头：“今天是我的责任。”\n\n"
                "她擦黑板、扫地、摆齐桌椅。夕阳照进教室，地板亮亮的。"
                "她把扫帚放回原处，才背上书包。\n\n"
                "第二天老师进门就笑了：“谢谢值日生，教室真舒服。”"
                "萱萱心里暖暖的：责任完成的感觉，比早点回家玩游戏还好。"
            ),
        },
    ],
    Category.CREATIVITY: [
        {
            "title": "纸箱里的宇宙飞船",
            "summary": "一个纸箱在孩子手里，变成了飞向星星的飞船。",
            "age_range": "4-8",
            "reading_minutes": 4,
            "tags": ["创造", "想象", "游戏"],
            "moral": "想象力能把普通的东西，变成最了不起的玩具。",
            "content": (
                "快递纸箱空了。妈妈正要收起来，朵朵喊：“等等！它可以是飞船！”\n\n"
                "她画上圆形窗户，贴上彩色贴纸当按钮，用勺子当操纵杆。"
                "弟弟戴上纸做的头盔：“准备起飞！”\n\n"
                "纸箱飞船穿过客厅“银河”，绕过沙发“行星”，"
                "在地毯“月亮”上软着陆。他们笑得打滚。\n\n"
                "爸爸路过问：“你们去了哪里？”"
                "朵朵说：“去了只有想象力才买得到票的地方。”\n\n"
                "晚上，纸箱安静地待在角落。朵朵知道："
                "明天它还可以是城堡、火车，或者海底潜水艇。"
            ),
        },
        {
            "title": "会唱歌的颜色",
            "summary": "小朋友发现不同颜色也能“唱”出不同心情的歌。",
            "age_range": "5-9",
            "reading_minutes": 4,
            "tags": ["创造", "艺术", "表达"],
            "moral": "用自己的方式表达心情，世界会变得更丰富。",
            "content": (
                "美术课上，老师说：“今天不用画一样的画。"
                "用颜色说说你的心情。”\n\n"
                "阳阳今天有点兴奋，就选了明亮的橙和黄，画成跳跃的小点；"
                "旁边的同学用蓝色画了一条安静的河。\n\n"
                "老师让大家给自己的画起名字。"
                "阳阳说：“这是《开心鼓点》。”同学们鼓掌。\n\n"
                "放学后，阳阳继续在本子里给颜色编故事："
                "绿色是森林的耳语，紫色是晚霞的披风。\n\n"
                "他忽然明白：创造不是要画得像谁，"
                "而是把心里的声音，用自己的方式说出来。"
            ),
        },
    ],
}


# 公有领域 / 经典寓言的转载示例（标明出处）
REPRINT_STORIES: list[dict] = [
    {
        "title": "乌鸦喝水",
        "summary": "聪明的乌鸦把石子投进瓶子，终于喝到了水。",
        "category": Category.SCIENCE,
        "age_range": "3-7",
        "reading_minutes": 3,
        "tags": ["智慧", "经典", "观察"],
        "moral": "遇到困难时，动动脑筋，办法往往比力气更有用。",
        "source_type": StorySourceType.REPRINT,
        "attribution": StoryAttribution(
            author="《伊索寓言》传统故事",
            year=1484,
            source_name="Aesop's Fables（公有领域）",
            source_url="https://en.wikipedia.org/wiki/The_Crow_and_the_Pitcher",
            license_note="公有领域经典寓言，中文叙述为教育改写",
        ),
        "content": (
            "一只乌鸦口渴了，到处找水喝。它看见一个瓶子，里面有一点水，"
            "可是瓶口很小，水又很少，乌鸦的嘴伸不进去。\n\n"
            "怎么办呢？乌鸦看见旁边有许多小石子，忽然有了主意。"
            "它把石子一颗一颗放进瓶子里。瓶子里的水渐渐升高，"
            "乌鸦就喝着水了。\n\n"
            "这个故事告诉我们：遇到困难要善于动脑，想办法。"
        ),
    },
    {
        "title": "龟兔赛跑",
        "summary": "骄傲的兔子睡着了，坚持到底的乌龟赢得了比赛。",
        "category": Category.DILIGENCE,
        "age_range": "3-8",
        "reading_minutes": 3,
        "tags": ["坚持", "谦虚", "经典"],
        "moral": "骄傲使人落后，坚持和认真往往比天赋更重要。",
        "source_type": StorySourceType.REPRINT,
        "attribution": StoryAttribution(
            author="《伊索寓言》传统故事",
            year=1484,
            source_name="Aesop's Fables（公有领域）",
            source_url="https://en.wikipedia.org/wiki/The_Tortoise_and_the_Hare",
            license_note="公有领域经典寓言，中文叙述为教育改写",
        ),
        "content": (
            "兔子和乌龟赛跑。兔子跑得很快，心想：“乌龟那么慢，我先睡一会儿。”"
            "结果它真的在路边睡着了。\n\n"
            "乌龟一步一步坚持往前爬，超过了睡觉的兔子，先到了终点。"
            "兔子醒来拼命跑，已经来不及了。\n\n"
            "这个故事提醒我们：不要骄傲，做事要有始有终。"
        ),
    },
    {
        "title": "农夫与蛇（教育警示版）",
        "summary": "善意也要懂得分辨，保护自己同样重要。",
        "category": Category.RESPONSIBILITY,
        "age_range": "7-10",
        "reading_minutes": 4,
        "tags": ["分辨", "安全", "经典"],
        "moral": "帮助别人很重要，也要学会保护自己、分辨危险。",
        "source_type": StorySourceType.REPRINT,
        "attribution": StoryAttribution(
            author="《伊索寓言》传统故事",
            year=1484,
            source_name="Aesop's Fables（公有领域）",
            source_url="https://en.wikipedia.org/wiki/The_Farmer_and_the_Viper",
            license_note="公有领域经典寓言；本站以儿童安全教育角度温和改写",
        ),
        "content": (
            "冬天，一位农夫看见路边有一条冻僵的小蛇，心里不忍，"
            "就把它放进怀里想暖一暖。蛇渐渐苏醒，却咬了农夫一口。\n\n"
            "农夫后悔地说：“我好心帮助，却没有先想清楚它会不会伤害我。”\n\n"
            "这个故事想告诉小朋友：善良很可贵，但也要学会保护自己——"
            "遇到陌生或危险的情况，先告诉爸爸妈妈或老师，再决定怎么帮助。"
        ),
    },
]


def _pick_unused_original(category: Category, used_titles: set[str]) -> dict | None:
    templates = STORY_TEMPLATES.get(category, [])
    candidates = [t for t in templates if t["title"] not in used_titles]
    if not candidates:
        # 标题加日期后缀，允许复用模板并略作变化
        base = random.choice(templates) if templates else None
        if not base:
            return None
        variant = dict(base)
        variant["title"] = f"{base['title']}（新编）"
        return variant
    return random.choice(candidates)


def generate_original_story(
    category: Category | None = None,
    generated_date: str | None = None,
) -> Story:
    """生成一篇原创教育故事并保存到本地文件。"""
    existing = storage.list_stories(limit=500)
    used_titles = {s.title for s in existing}

    cat = category or random.choice(list(Category))
    template = _pick_unused_original(cat, used_titles)
    if not template:
        raise RuntimeError(f"分类 {cat} 没有可用故事模板")

    today = generated_date or date.today().isoformat()
    story = Story(
        id=storage.new_story_id(),
        title=template["title"],
        summary=template["summary"],
        content=template["content"],
        category=cat,
        moral=template["moral"],
        age_range=template["age_range"],
        reading_minutes=template["reading_minutes"],
        source_type=StorySourceType.ORIGINAL,
        attribution=None,
        tags=template["tags"],
        created_at=storage.utc_now(),
        generated_date=today,
    )
    return storage.save_story(story)


def generate_reprint_story(generated_date: str | None = None) -> Story | None:
    """从公有领域经典库中选取一篇转载故事（含完整出处）。"""
    existing = storage.list_stories(limit=500)
    used_titles = {s.title for s in existing}
    candidates = [r for r in REPRINT_STORIES if r["title"] not in used_titles]
    if not candidates:
        return None

    data = random.choice(candidates)
    today = generated_date or date.today().isoformat()
    story = Story(
        id=storage.new_story_id(),
        title=data["title"],
        summary=data["summary"],
        content=data["content"],
        category=data["category"],
        moral=data["moral"],
        age_range=data["age_range"],
        reading_minutes=data["reading_minutes"],
        source_type=StorySourceType.REPRINT,
        attribution=data["attribution"],
        tags=data["tags"],
        created_at=storage.utc_now(),
        generated_date=today,
    )
    return storage.save_story(story)


def generate_daily_stories(count: int = 3) -> list[Story]:
    """每天生成指定数量的故事：优先原创，偶尔加入一篇转载经典。"""
    today = date.today().isoformat()
    stories: list[Story] = []

    # 约 1/3 概率包含一篇转载（若还有未收录的经典）
    include_reprint = random.random() < 0.34
    if include_reprint:
        reprint = generate_reprint_story(generated_date=today)
        if reprint:
            stories.append(reprint)

    categories = list(Category)
    random.shuffle(categories)
    while len(stories) < count:
        cat = categories[len(stories) % len(categories)]
        stories.append(
            generate_original_story(category=cat, generated_date=today)
        )

    return stories[:count]


def seed_if_empty() -> list[Story]:
    """若本地无故事，则预置若干原创与转载故事。"""
    if storage.count_stories() > 0:
        return []

    seeded: list[Story] = []
    # 每个分类至少一篇原创
    for cat in Category:
        seeded.append(generate_original_story(category=cat, generated_date=date.today().isoformat()))

    # 加入全部转载经典
    for data in REPRINT_STORIES:
        story = Story(
            id=storage.new_story_id(),
            title=data["title"],
            summary=data["summary"],
            content=data["content"],
            category=data["category"],
            moral=data["moral"],
            age_range=data["age_range"],
            reading_minutes=data["reading_minutes"],
            source_type=StorySourceType.REPRINT,
            attribution=data["attribution"],
            tags=data["tags"],
            created_at=storage.utc_now(),
            generated_date=date.today().isoformat(),
        )
        seeded.append(storage.save_story(story))

    return seeded
