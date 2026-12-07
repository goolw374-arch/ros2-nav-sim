# 迭代计划

## v0.1（已完成）
- [x] Ubuntu 22.04 + ROS 2 Humble + Gazebo Fortress 环境
- [x] slam_toolbox 建图并保存地图
- [x] Nav2 导航到点，`Feedback: reached`

## v0.2（下一步，预计 3–5 天）
- [ ] 把 launch / rviz / 地图配置从本地搬进 `assets/`，做到 clone 就能跑
- [ ] 换成多场景 world（走廊 / 房间 / 障碍场），验证地图复用
- [ ] 加动态障碍物，调 DWA 参数
- [ ] 记录导航成功率（10 次发点成功几次）

## v0.3（进阶，预计 1–2 周）
- [ ] 重定位失败恢复（AMCL 失锁时自动重定位）
- [ ] 多机协同（两台小车同一地图）
- [ ] 接真实小车（TurtleBot3 / 自建）

## 不做
- 不做 SLAM 算法改进（用的是开源 slam_toolbox）
- 不做 VSLAM（没相机数据）
