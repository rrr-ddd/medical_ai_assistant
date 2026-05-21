<template>
  <view class="page">

    <view class="title-box">
      <view class="title">AI医疗助手</view>
      <view class="sub">欢迎回来，请登录</view>
    </view>

    <view class="card">

      <input v-model="username" placeholder="请输入用户名" class="input" />
      <input v-model="password" placeholder="请输入密码" password class="input" />

      <button class="btn" :disabled="loading" @click="login">
        {{ loading ? "登录中..." : "登录" }}
      </button>

      <view class="link" @click="goRegister">
        还没有账号？去注册
      </view>

      <view class="msg">{{ msg }}</view>

    </view>

  </view>
</template>

<script>
export default {
  data() {
    return {
      username: "",
      password: "",
      msg: "",
      loading: false
    }
  },

  methods: {

    login() {

      if (!this.username || !this.password) {
        this.msg = "请输入用户名和密码"
        return
      }

      this.loading = true

      uni.request({
        url: "http://127.0.0.1:8000/api/login/",
        method: "POST",
        data: {
          username: this.username,
          password: this.password
        },

        success: (res) => {

          this.msg = res.data.message

          if (res.data.code === 0) {

            uni.setStorageSync("user", res.data.data)

            uni.showToast({
              title: "登录成功",
              icon: "success"
            })

            setTimeout(() => {
              uni.reLaunch({
                url: "/pages/index/index"
              })
            }, 800)

          }
        },

        fail: () => {
          this.msg = "网络错误"
        },

        complete: () => {
          this.loading = false
        }
      })
    },

    goRegister() {
      uni.navigateTo({
        url: "/pages/register/register"
      })
    }

  }
}
</script>

<style>
.page{
  height:100vh;
  background: linear-gradient(135deg,#2563eb,#60a5fa);
  display:flex;
  flex-direction:column;
  justify-content:center;
  align-items:center;
}

.title-box{
  text-align:center;
  color:white;
  margin-bottom:40rpx;
}

.title{
  font-size:48rpx;
  font-weight:bold;
}

.sub{
  font-size:26rpx;
  opacity:0.9;
  margin-top:10rpx;
}

.card{
  width:80%;
  background:white;
  padding:40rpx;
  border-radius:30rpx;
  box-shadow:0 10rpx 30rpx rgba(0,0,0,0.2);
}

.input{
  height:80rpx;
  background:#f3f4f6;
  border-radius:16rpx;
  padding:0 20rpx;
  margin-bottom:20rpx;
}

.btn{
  background:#2563eb;
  color:white;
  border-radius:16rpx;
  margin-top:10rpx;
}

.link{
  margin-top:20rpx;
  text-align:center;
  color:#2563eb;
  font-size:26rpx;
}

.msg{
  margin-top:10rpx;
  text-align:center;
  color:red;
  font-size:24rpx;
}
</style>