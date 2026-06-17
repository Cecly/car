<template>
  <div id="center">
    <div class="up">
      <div
        class="bg-color-black item"
        v-for="item in titleItem"
        :key="item.title"
      >
        <p class="title-text">{{ item.title }}</p>
        <dv-digital-flop
          v-if="item.number"
          class="dv-dig-flop"
          :config="item.number"
        />
        <div v-else class="text-value">{{ item.text }}</div>
      </div>
    </div>

    <div class="down">
      <div class="ranking bg-color-black">
        <span class="icon"></span>
        <span class="ranking-title">汽车品牌榜</span>
        <dv-scroll-ranking-board
          class="dv-scr-rank-board"
          :config="ranking"
        />
      </div>

      <div class="percent">
        <div class="item bg-color-black">
          <span>油车占有率</span>
          <CenterChart
            :id="rate[0].id"
            :tips="rate[0].tips"
            :colorObj="rate[0].colorData"
          />
        </div>
        <div class="item bg-color-black">
          <span>电车占有率</span>
          <CenterChart
            :id="rate[1].id"
            :tips="rate[1].tips"
            :colorObj="rate[1].colorData"
          />
        </div>
        <div class="water bg-color-black">
          <dv-water-level-pond
            class="dv-wa-le-po"
            :config="water"
          />
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import CenterChart from '@/components/echart/center/centerChartRate'

export default {
  components: {
    CenterChart
  },
  async mounted() {
    try {
      const res = await this.$http.get('myApp/center/')
      const { data } = res
      console.log('接口返回 data 所有字段:', Object.keys(data))
      console.log('接口返回完整 data:', data)

      // 排行榜数据
      this.ranking = {
        ...this.ranking,
        data: data.lastSortlist || []
      }

      // 车辆总数据
      this.titleItem[0].number = {
        ...this.titleItem[0].number,
        number: [data.sumCar]
      }

      // 销售最多汽车
      this.$set(this.titleItem[1], 'text', data.topCar + ' (' + data.highVolume + ')')

      // 销售最多车型
      this.$set(this.titleItem[3], 'text', data.mostModel)

      // 车型最多品牌
      this.$set(this.titleItem[4], 'text', data.mostBrand)

      // 车辆最高销售额
      this.titleItem[2].number = {
        ...this.titleItem[2].number,
        number: [data.highPrice]
      }

      // 车辆平均价格
      this.titleItem[5].number = {
        ...this.titleItem[5].number,
        number: [data.averagePrice]
      }

      // 油车占有率
      this.$set(this.rate[0], 'tips', data.oilRate)
      console.log('油车占有率:', data.oilRate)

      // 电车占有率
      this.$set(this.rate[1], 'tips', data.electricRate)
      console.log('电车占有率:', data.electricRate)

      // 混合比例（水球图）
      this.water = {
        ...this.water,
        data: [data.mixRate]
      }
      console.log('混合比例:', data.mixRate)
    } catch (err) {
      console.error('接口报错:', err)
    }
  },
  data() {
    return {
      titleItem: [
        {
          title: '车辆总数据',
          number: {
            number: [0],
            toFixed: 0,
            textAlign: 'left',
            content: '{nt}',
            style: { fontSize: 26 }
          }
        },
        {
          title: '销售最多汽车',
          text: '-'
        },
        {
          title: '车辆最高销售额',
          number: {
            number: [0],
            toFixed: 1,
            textAlign: 'left',
            content: '{nt}万',
            style: { fontSize: 26 }
          }
        },
        {
          title: '销售最多车型',
          text: '-'
        },
        {
          title: '车型最多品牌',
          text: '-'
        },
        {
          title: '车辆平均价格',
          number: {
            number: [0],
            toFixed: 1,
            textAlign: 'left',
            content: '{nt}万',
            style: { fontSize: 26 }
          }
        }
      ],
      ranking: {
        // data: [
        //   { name: '周口', value: 55 },
        //   { name: '南阳', value: 120 },
        //   { name: '西峡', value: 78 },
        //   { name: '驻马店', value: 66 },
        //   { name: '新乡', value: 80 },
        //   { name: '新乡2', value: 80 },
        //   { name: '新乡3', value: 80 },
        //   { name: '新乡4', value: 80 },
        //   { name: '新乡5', value: 80 },
        //   { name: '新乡6', value: 80 }
        // ],
        carousel: 'single',
        unit: '类'
      },
      water: {
        data: [24, 45],
        shape: 'roundRect',
        formatter: '{value}%',
        waveNum: 3
      },
      rate: [
        {
          id: 'centerRate1',
          tips: 60,
          colorData: {
            textStyle: '#3fc0fb',
            series: {
              color: ['#00bcd44a', 'transparent'],
              dataColor: { normal: '#03a9f4', shadowColor: '#97e2f5' }
            }
          }
        },
        {
          id: 'centerRate2',
          tips: 40,
          colorData: {
            textStyle: '#67e0e3',
            series: {
              color: ['#faf3a378', 'transparent'],
              dataColor: { normal: '#ff9800', shadowColor: '#fcebad' }
            }
          }
        }
      ]
    }
  }
}
</script>

<style lang="scss" scoped>
#center {
  display: flex;
  flex-direction: column;

  .up {
    width: 100%;
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;

    .item {
      border-radius: 6px;
      padding: 10px 12px;
      margin-top: 8px;
      width: 32%;
      height: 88px;
      box-sizing: border-box;

      .title-text {
        margin: 0 0 6px;
        font-size: 15px;
        font-weight: bold;
        color: #3fc0fb; /* 强制亮蓝色，黑底必可见 */
      }

      .dv-dig-flop {
        width: 100%;
        height: 36px;
      }
      .text-value {
        font-size: 22px;
        font-weight: bold;
        color: #3fc0fb;
        line-height: 36px;
      }
    }
  }

  .down {
    padding: 6px 4px 0;
    width: 100%;
    display: flex;
    height: 255px;
    justify-content: space-between;

    .bg-color-black {
      background: #000; /* 你大屏常用黑底 */
      border-radius: 5px;
    }

    .ranking {
      padding: 10px;
      width: 59%;

      .ranking-title {
        color: #fff;
        font-size: 16px;
        font-weight: bold;
        margin-left: 6px;
      }

      .dv-scr-rank-board {
        height: 225px;
      }
    }

    .percent {
      width: 40%;
      display: flex;
      flex-wrap: wrap;

      .item {
        width: 50%;
        height: 120px;
        display: flex;
        flex-direction: column;
        align-items: center;

        span {
          margin-top: 8px;
          font-size: 14px;
          color: #fff;
        }
      }

      .water {
        width: 100%;
        height: 120px;

        .dv-wa-le-po {
          width: 100%;
          height: 100%;
        }
      }
    }
  }
}
</style>