<template>
  <div id="centerRight2">
    <div class="bg-color-black">
      <div class="d-flex pt-2 pl-2">
        <span>
          <icon name="align-left" class="text-icon"></icon>
        </span>
        <span style="font-size: 16px;" class="text mx-2">汽车销售价格分布</span>
      </div>
      <div class="d-flex ai-center flex-column body-box">
        <dv-capsule-chart v-if="config.data && config.data.length" class="dv-cap-chart" :config="config" :key="config.data.map(d => d.name + d.value).join('')"/>
        <div v-else class="dv-cap-chart" style="display:flex;align-items:center;justify-content:center;color:#999">暂无数据</div>
        <dv-active-ring-chart :config="configTwo" style="width:320px;height:250px" v-bind:key="configTwo.data[0].value"/>
      </div>
    </div>
  </div>
</template>

<script>
// import centerRight2Chart1 from '@/components/echart/centerRight/centerRightChart'

export default {
  data() {
    return {
      config: {
        unit: '台',
        data: [
          {
            name: '南阳',
            value: 167
          },
          {
            name: '周口',
            value: 67
          },
          {
            name: '漯河',
            value: 123
          },
          {
            name: '郑州',
            value: 55
          },
          {
            name: '西峡',
            value: 98
          }
        ],
        util:'台'
      },
      configTwo:{
        data:[
          {name: '南阳',
            value: 167
          },
        ],
        radius:'60%',
        activeRadius: '73%'
      }
    }
  },
  async mounted(){
    try {
      const res = await this.$http.get('myApp/centerRight')
      const data = res.data.realData || []
      this.$set(this.config, 'data', data)
      this.$set(this.configTwo, 'data', data)
    } catch (e) {
      console.error('接口请求失败:', e)
    }
  },
  components: {
    // centerRight2Chart1
  }
}
</script>

<style lang="scss" scoped>
#centerRight2 {
  $box-height: 410px;
  $box-width: 340px;
  padding: 5px;
  height: $box-height;
  width: $box-width;
  border-radius: 5px;
  .bg-color-black {
    padding: 5px;
    height: $box-height;
    width: $box-width;
    border-radius: 10px;
  }
  .text {
    color: #c3cbde;
  }
  .body-box {
    border-radius: 10px;
    overflow: hidden;
    .dv-cap-chart {
      width: 100%;
      height: 160px;
    }
  }
}
</style>
