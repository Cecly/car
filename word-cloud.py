import jieba
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import numpy as np
from PIL import Image
from pymysql import connect
from pymysql.err import MySQLError
import random

# 解决Matplotlib中文、负号乱码
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False

# 大屏风格多彩配色（蓝、青、黄、绿、紫、粉）
COLORS = [
    "#4dabf7", "#339af0", "#228be6",  # 蓝色系
    "#22b8cf", "#15aabf", "#1098ad",  # 青色系
    "#fcc419", "#fab005", "#f59f00",  # 黄色系
    "#51cf66", "#40c057", "#37b24d",  # 绿色系
    "#cc5de8", "#be4bdb", "#ae3ec9",  # 紫色系
    "#f06595", "#e64980", "#d6336c",  # 粉色系
    "#ff6b6b", "#fa5252", "#f03e3e",  # 红色系
]


def random_color_func(word=None, font_size=None, position=None,
                      orientation=None, font_path=None, random_state=None):
    return random.choice(COLORS)


def create_wordcloud(field, target_image_src, res_image_src):
    """
    从MySQL读取指定字段，生成自定义形状多彩词云
    :param field: 数据库字段名
    :param target_image_src: 词云蒙版图片路径
    :param res_image_src: 生成后词云保存路径
    """
    db_config = {
        "host": "localhost",
        "user": "root",
        "password": "0618",
        "database": "cartdata",
        "port": 3306,
        "charset": "utf8mb4"
    }

    con = None
    cursor = None
    try:
        con = connect(**db_config)
        cursor = con.cursor()

        sql = f"SELECT {field} FROM carinfo"
        cursor.execute(sql)
        data = cursor.fetchall()

        text = ""
        for row in data:
            content = row[0]
            if content and content.strip():
                text += content

        if not text:
            print("警告：查询字段无有效文本数据！")
            return

        # 结巴分词
        word_list = jieba.cut(text, cut_all=False)
        cut_text = " ".join(word_list)

        # 加载蒙版图片，缩放到 500x300，再处理为标准二值蒙版
        mask_img = Image.open(target_image_src).convert("RGBA")
        mask_img = mask_img.resize((450, 300), Image.LANCZOS)
        mask_arr = np.array(mask_img)
        r, g, b, a = mask_arr[:, :, 0], mask_arr[:, :, 1], mask_arr[:, :, 2], mask_arr[:, :, 3]
        # 背景：接近纯白(RGB均>240) 或 透明(alpha<128) 的区域设为255(被遮罩/不填词)
        is_bg = ((r > 240) & (g > 240) & (b > 240)) | (a < 128)
        mask_arr = np.where(is_bg, 255, 0).astype(np.uint8)

        # 配置词云：形状蒙版 + 多彩 + 深色背景
        wc = WordCloud(
            font_path=r"C:\Windows\Fonts\simhei.ttf",
            mask=mask_arr,
            background_color="#04122c",
            color_func=random_color_func,
            max_words=2000,
            scale=1,
            collocations=False,
            prefer_horizontal=0.7,
            margin=2,
        )

        wc.generate_from_text(cut_text)

        # 直接用 WordCloud 保存，无白边
        wc.to_file(res_image_src)
        print(f"词云生成成功，已保存至：{res_image_src}")

    except MySQLError as e:
        print(f"数据库操作异常：{e}")
    except Exception as e:
        print(f"程序异常：{e}")
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()


if __name__ == "__main__":
    create_wordcloud(
        field="manufacturer",
        target_image_src="big-screen-vue-datav-master/big-screen-vue-datav-master/public/PixPin_2026-06-12_21-23-45.png",
        res_image_src="big-screen-vue-datav-master/big-screen-vue-datav-master/public/wordcloud.png"
    )