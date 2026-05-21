<template>
  <view class="page">

    <view class="top">
      <text class="title">药品查询</text>
      <text class="desc">查询常见药物信息</text>
    </view>

    <view class="search-box">
      <input
        v-model="keyword"
        placeholder="请输入药品名称"
        class="input"
      />

      <button class="btn" @click="searchDrug">
        立即查询
      </button>
    </view>

    <view v-if="drug.name" class="card">

      <view class="drug-name">
        {{ drug.name }}
      </view>

      <view class="tag">
        {{ drug.type }}
      </view>

      <view class="item">
        <text class="label">药品作用：</text>
        <text>{{ drug.effect }}</text>
      </view>

      <view class="item">
        <text class="label">使用方法：</text>
        <text>{{ drug.usage }}</text>
      </view>

      <view class="item">
        <text class="label">注意事项：</text>
        <text>{{ drug.warning }}</text>
      </view>

    </view>

  </view>
</template>

<script>
export default {
  data() {
    return {
      keyword: "",

      drug: {}
    }
  },

  methods: {
    searchDrug() {

      const db = {
        "布洛芬": {
          name: "布洛芬",
          type: "解热镇痛药",
          effect: "用于缓解发烧、头痛、牙痛、肌肉痛。",
          usage: "成人一次1片，每日2~3次。",
          warning: "胃病患者慎用，避免空腹服用。"
        },

        "感冒灵": {
          name: "感冒灵",
          type: "感冒药",
          effect: "缓解感冒引起的头痛、鼻塞、发热。",
          usage: "一次1袋，一日3次。",
          warning: "服药期间避免饮酒。"
        },

        "阿莫西林": {
          name: "阿莫西林",
          type: "抗生素",
          effect: "用于细菌感染治疗。",
          usage: "遵医嘱服用。",
          warning: "青霉素过敏者禁用。"
        }
      }

      if (!this.keyword) {
        uni.showToast({
          title: "请输入药品名",
          icon: "none"
        })
        return
      }

      if (db[this.keyword]) {
        this.drug = db[this.keyword]
      } else {
        this.drug = {
          name: this.keyword,
          type: "暂无分类",
          effect: "暂无该药品信息。",
          usage: "请咨询医生。",
          warning: "请勿自行大量服药。"
        }
      }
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

.top{
  margin-bottom:40rpx;
}

.title{
  font-size:46rpx;
  font-weight:bold;
  color:#2563eb;
}

.desc{
  display:block;
  margin-top:10rpx;
  color:#666;
}

.search-box{
  background:white;
  padding:30rpx;
  border-radius:24rpx;
  box-shadow:0 4rpx 16rpx rgba(0,0,0,0.06);
}

.input{
  height:80rpx;
  background:#f3f4f6;
  border-radius:16rpx;
  padding:0 20rpx;
}

.btn{
  margin-top:20rpx;
  background:#2563eb;
  color:white;
  border-radius:16rpx;
}

.card{
  margin-top:30rpx;
  background:white;
  padding:30rpx;
  border-radius:24rpx;
  box-shadow:0 4rpx 16rpx rgba(0,0,0,0.06);
}

.drug-name{
  font-size:42rpx;
  font-weight:bold;
  color:#111;
}

.tag{
  display:inline-block;
  margin-top:10rpx;
  background:#10b981;
  color:white;
  padding:8rpx 18rpx;
  border-radius:999rpx;
  font-size:24rpx;
}

.item{
  margin-top:25rpx;
  line-height:1.8;
  color:#444;
}

.label{
  font-weight:bold;
  color:#111;
}
</style>