# ROS 2 建图与 Nav2 导航（仿真）

在 VMware 的 Ubuntu 22.04 上从零搭 ROS 2 Humble + Gazebo Fortress，用 slam_toolbox 建图、Nav2 自主导航，跑到 `Feedback: reached`。

![Nav2 到点](docs/figures/nav-reached.png)

## 30 秒看懂

**做了什么**：在 VMware 虚拟机的 Ubuntu 22.04 上从零搭 ROS 2 Humble + Gazebo Fortress，用 slam_toolbox 建图、Nav2 自主导航。

**能到什么程度**：建出 101×160 格（0.05 m/格，约 5×8 m）的地图；在 RViz 里点一个目标点，Nav2 自己规划并开过去，面板显示 `Feedback: reached`、剩余距离 0.00 m。

**说明书**：[建图导航手册.md](docs/建图导航手册.md) 863 行，从装系统到到点验证，含六个踩过的坑。

## 流程

![导航流程](docs/figures/导航流程.png)

## 当前状态

| 环节 | 状态 | 证据 |
|---|---|---|
| 环境搭建 | ✅ | Ubuntu 22.04.5 + Humble + Ignition Fortress 6.18 |
| 建图 | ✅ | 保存 `vm_map_01.pgm`，101 × 160 格，0.05 m/格（约 5 × 8 m） |
| 导航 | ✅ | RViz 发 `2D Goal Pose`，Nav2 规划执行，`Feedback: reached`，剩余 0.00 m |
| 真车 | ❌ | 只在仿真里跑通 |
| 动态障碍 | ❌ | 没做 |

## 项目结构

```
ros2-nav-sim/
├── README.md
├── ROADMAP.md
├── AI_USAGE.md
├── docs/
│   ├── 建图导航手册.md      # 863 行完整手册：装机、启动、踩坑
│   └── figures/nav-reached.png
└── assets/                 # 预留：地图、launch、rviz 配置
```

## 手册内容

[建图导航手册.md](docs/建图导航手册.md) 覆盖：

1. 虚拟网络修复 + cloud-init 无人值守装机
2. ROS 2 Humble + Gazebo Fortress 安装
3. 仿真世界与机器人模型
4. slam_toolbox 建图、`map_saver_cli` 存图
5. Nav2 启动、RViz 设点、到点验证
6. 六个常见坑（Xvfb 无头显示、VNC、TF 缺 `map→odom`、costmap 不更新等）

## 关键命令

```bash
# 建图
ros2 launch slam_toolbox online_async_launch.py
ros2 run nav2_map_server map_saver_cli -f ~/maps/vm_map_01

# 导航
ros2 launch nav2_bringup bringup_launch.py map:=~/maps/vm_map_01.yaml
```

## 已知问题

1. 没上真车，全是仿真
2. 只用了一个固定场景，没有多场景泛化
3. 没有动态障碍物，DWA 没调过避障
4. 重定位失败恢复没做

## AI 使用说明

见 [AI_USAGE.md](AI_USAGE.md)。

## 授权

MIT
