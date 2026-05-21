<template>
  <view class="page">
    <text class="title">历史记录</text>

    <view v-if="list.length === 0" class="empty">
      暂无历史记录
    </view>

    <view class="card" v-for="(item,index) in list" :key="index">
      <view class="q">
        问题：{{ item.question }}
      </view>

      <view class="a">
        回复：{{ item.answer }}
      </view>

      <view class="time">
        {{ item.time }}
      </view>
    </view>

    <button class="clear-btn" @click="clearHistory">
      清空记录
    </button>
  </view>
</template>

<script>
export default {
  data() {
    return {
      list: []
    }
  },

  onShow() {
    this.list = uni.getStorageSync('history') || []
  },

  methods: {
    clearHistory() {
      uni.removeStorageSync('history')

      this.list = []

      uni.showToast({
        title: '已清空'
      })
    }
  }
}
</script>

<style>
.page{
  padding:30rpx;
  background:#f5f7fb;
  min-height:100vh;
}

.title{
  font-size:44rpx;
  font-weight:bold;
  margin-bottom:30rpx;
  color:#2563eb;
}

.empty{
  text-align:center;
  color:#999;
  margin-top:100rpx;
}

.card{
  background:white;
  padding:25rpx;
  border-radius:20rpx;
  margin-bottom:20rpx;
  box-shadow:0 4rpx 12rpx rgba(0,0,0,0.05);
}

.q{
  font-weight:bold;
  margin-bottom:15rpx;
  color:#111;
}

.a{
  color:#444;
  line-height:1.6;
}

.time{
  margin-top:15rpx;
  font-size:24rpx;
  color:#999;
}

.clear-btn{
  margin-top:40rpx;
  background:#ef4444;
  color:white;
  border-radius:16rpx;
}
</style>