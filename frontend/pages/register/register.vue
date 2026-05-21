<template>
  <view class="page">

    <view class="title-box">
      <view class="title">用户注册</view>
      <view class="sub">创建你的医疗账号</view>
    </view>

    <view class="card">

      <input v-model="username" placeholder="请输入用户名" class="input" />
      <input v-model="password" placeholder="请输入密码" password class="input" />
      <input v-model="confirm" placeholder="确认密码" password class="input" />

      <button class="btn" @click="register">
        注册
      </button>

      <view class="link" @click="goLogin">
        已有账号？去登录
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
      confirm: "",
      msg: ""
    }
  },

  methods: {

    register() {

      if (!this.username || !this.password) {
        this.msg = "请填写完整信息"
        return
      }

      if (this.password !== this.confirm) {
        this.msg = "两次密码不一致"
        return
      }

      uni.request({
        url: "http://127.0.0.1:8000/api/register/",
        method: "POST",
        data: {
          username: this.username,
          password: this.password
        },

        success: (res) => {

          this.msg = res.data.message

          if (res.data.code === 0) {

            uni.showToast({
              title: "注册成功",
              icon: "success"
            })

            setTimeout(() => {
              uni.redirectTo({
                url: "/pages/login/login"
              })
            }, 800)

          }
        }
      })
    },

    goLogin() {
      uni.redirectTo({
        url: "/pages/login/login"
      })
    }

  }
}
</script>

<style>
.page{
  height:100vh;
  background: linear-gradient(135deg,#10b981,#34d399);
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
  background:#10b981;
  color:white;
  border-radius:16rpx;
}

.link{
  margin-top:20rpx;
  text-align:center;
  color:#10b981;
  font-size:26rpx;
}

.msg{
  margin-top:10rpx;
  text-align:center;
  color:red;
  font-size:24rpx;
}
</style>