<template>
  <view class="page">

    <!-- 顶部 -->
    <view class="banner">
      <view>
        <view class="banner-title">
          AI 医疗助手
        </view>
        <view class="banner-desc">
          智能健康咨询平台
        </view>
      </view>

      <view class="doctor">🩺</view>
    </view>

    <!-- 输入 -->
    <view class="card">
      <view class="section-title">健康咨询</view>

      <textarea
        v-model="question"
        placeholder="请输入你的症状，例如：头痛发烧怎么办？"
        class="input"
      />

      <button class="ask-btn" :disabled="loading" @click="askAI">
        {{ loading ? "AI分析中..." : "AI立即分析" }}
      </button>
    </view>

    <!-- 回复 -->
    <view class="reply-card" v-if="answer">
      <view class="reply-top">
        <view class="ai-avatar">AI</view>
        <view class="ai-name">医疗AI助手</view>
      </view>

      <view class="reply-text">
        {{ answer }}
      </view>
    </view>

    <!-- 功能入口 -->
    <view class="menu">
      <navigator url="/pages/drug/drug" class="menu-item">
        <view class="icon">💊</view>
        <view class="menu-text">药品查询</view>
      </navigator>

      <navigator url="/pages/history/history" class="menu-item">
        <view class="icon">📋</view>
        <view class="menu-text">历史记录</view>
      </navigator>
    </view>

  </view>
</template>

<script>
export default {
  data() {
    return {
      question: "",
      answer: "",
      loading: false
    }
  },

  onShow() {
    const user = uni.getStorageSync("user")

    if (!user) {
      uni.reLaunch({
        url: "/pages/login/login"
      })
    }
  },

  methods: {
    askAI() {
      if (!this.question) {
        uni.showToast({
          title: "请输入问题",
          icon: "none"
        })
        return
      }

      this.loading = true

      uni.request({
        url: "http://127.0.0.1:8000/api/chat/",
        method: "POST",
        data: {
          message: this.question
        },

        success: (res) => {

          // ⚠️ 统一字段：answer
          this.answer = res.data.answer

          // ✅ 写入历史记录（关键）
          let history = uni.getStorageSync("history") || []

          history.unshift({
            question: this.question,
            answer: res.data.answer,
            time: new Date().toLocaleString()
          })

          uni.setStorageSync("history", history)
        },

        fail: () => {
          this.answer = "服务器连接失败"
        },

        complete: () => {
          this.loading = false
        }
      })
    }
  }
}
</script>

<style>
page{
  background:#f4f7fb;
}

.page{
  padding:30rpx;
}

/* banner */
.banner{
  background:linear-gradient(135deg,#2563eb,#3b82f6);
  border-radius:32rpx;
  padding:40rpx;
  color:white;
  display:flex;
  justify-content:space-between;
  align-items:center;
}

.banner-title{
  font-size:52rpx;
  font-weight:bold;
}

.banner-desc{
  margin-top:14rpx;
  font-size:28rpx;
  opacity:0.9;
}

.doctor{
  font-size:90rpx;
}

/* card */
.card{
  background:white;
  margin-top:30rpx;
  border-radius:28rpx;
  padding:30rpx;
}

.section-title{
  font-size:34rpx;
  font-weight:bold;
  margin-bottom:24rpx;
}

.input{
  width:100%;
  height:220rpx;
  background:#f3f4f6;
  border-radius:20rpx;
  padding:20rpx;
}

.ask-btn{
  margin-top:24rpx;
  background:#2563eb;
  color:white;
  border-radius:18rpx;
}

/* reply */
.reply-card{
  margin-top:30rpx;
  background:white;
  border-radius:28rpx;
  padding:30rpx;
}

.reply-top{
  display:flex;
  align-items:center;
}

.ai-avatar{
  width:70rpx;
  height:70rpx;
  border-radius:50%;
  background:#2563eb;
  color:white;
  display:flex;
  align-items:center;
  justify-content:center;
  font-weight:bold;
}

.ai-name{
  margin-left:20rpx;
  font-weight:bold;
}

.reply-text{
  margin-top:24rpx;
  line-height:1.8;
}

/* menu */
.menu{
  margin-top:30rpx;
  display:flex;
  justify-content:space-between;
}

.menu-item{
  width:48%;
  background:white;
  border-radius:24rpx;
  padding:40rpx 20rpx;
  text-align:center;
}

.icon{
  font-size:60rpx;
}

.menu-text{
  margin-top:16rpx;
  font-weight:bold;
}
</style>