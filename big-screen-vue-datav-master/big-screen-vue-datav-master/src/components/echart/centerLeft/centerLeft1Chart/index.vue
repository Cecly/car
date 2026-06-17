<template>
  <div>
    <div ref="chart" style="width: 300px; height: 260px;"></div>
    <div class="legend-wrap">
      <div
        v-for="(item, index) in cdata.seriesData"
        :key="item.name"
        class="legend-item"
      >
        <span class="dot" :style="{ background: colors[index % colors.length] }"></span>
        <span class="name">{{ item.name }}</span>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  data() {
    return {
      myChart: null, // 挂载图表实例
      currentIndex: 0,
      timer: null,
      colors: [
        '#37a2da', '#32c5e9', '#9fe6b8', '#ffdb5c',
        '#ff9f7f', '#fb7293', '#e7bcf3', '#8378ea',
        '#37a2da', '#32c5e9'
      ],
      cdata: {
        xData: ["data1", "data2", "data3", "data4", "data5", "data6"],
        seriesData: [
          { value: 10, name: "data1" },
          { value: 5, name: "data2" },
          { value: 15, name: "data3" },
          { value: 25, name: "data4" },
          { value: 20, name: "data5" },
          { value: 35, name: "data6" }
        ]
      }
    }
  },
  async mounted() {
    const res = await this.$http.get('myApp/centerLeft')
    this.$set(this.cdata, 'seriesData', res.data.lastPieList)
    this.$set(this.cdata, 'xData', res.data.lastPieList.map(item => item.name))
    console.log(this.cdata.seriesData)
    // 页面渲染完成后初始化图表
    this.initChart()
    this.loopAnimation()
    // 窗口自适应
    window.addEventListener('resize', () => {
      this.myChart && this.myChart.resize()
    })
  },
  updated() {
    this.initChart()
  },
  beforeDestroy() {
    // 组件销毁，释放实例，防止内存泄漏
    if (this.timer) {
      clearInterval(this.timer)
      this.timer = null
    }
    if (this.myChart) {
      this.myChart.dispose()
      this.myChart = null
    }
  },
  methods: {
    initChart() {
      // 初始化echarts实例
      if (!this.myChart) {
        this.myChart = this.$echarts.init(this.$refs.chart)
      }
      const option = {
        color: [
          "#37a2da",
          "#32c5e9",
          "#9fe6b8",
          "#ffdb5c",
          "#ff9f7f",
          "#fb7293",
          "#e7bcf3",
          "#8378ea"
        ],
        title: {
          text: '品牌销售量饼图',
          left: 'center',
          top: 10,
          textStyle: {
            color: '#fff',
            fontSize: 14
          }
        },
        tooltip: {
          trigger: "item",
          formatter: "{a} <br/>{b} : {c} ({d}%)"
        },
        legend: {
          show: false
        },
        series: [
          {
            name: "品牌销售量总占比",
            type: "pie",
            radius: [15, 60],
            roseType: "area",
            center: ["50%", "50%"],
            // 改用组件内定义的 cdata
            data: this.cdata.seriesData,
            label: {
              color: "#fff",
              fontSize: 10
            },
            labelLine: {
              lineStyle: {
                color: '#fff'
              }
            },
            emphasis: {
              itemStyle: {
                shadowBlur: 10,
                shadowOffsetX: 0
              },
              label: {
                show: true
              }
            }
          }
        ]
      }
      // 渲染图表
      this.myChart.setOption(option, true)
    },
    loopAnimation() {
      this.timer = setInterval(() => {
        this.myChart.dispatchAction({
          type: 'downplay',
          seriesIndex: 0,
          dataIndex: this.currentIndex
        })
        this.currentIndex = (this.currentIndex + 1) % this.cdata.seriesData.length

        this.myChart.dispatchAction({
          type: 'highlight',
          seriesIndex: 0,
          dataIndex: this.currentIndex
        })
      }, 2000)
    }
  }
}
</script>

<style lang="scss" scoped>
.chart-box {
  padding: 10px;
}
.legend-wrap {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  padding: 0 10px;
  gap: 8px 16px;
}
.legend-item {
  display: flex;
  align-items: center;
  font-size: 12px;
  color: #fff;
}
.dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  margin-right: 6px;
  display: inline-block;
}
.name {
  white-space: nowrap;
}
</style>