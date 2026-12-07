# ROS 2 建图与 Nav2 导航（仿真）

在 VMware 的 Ubuntu 22.04 上从零搭 ROS 2 Humble + Gazebo Fortress，用 slam_toolbox 建图、Nav2 自主导航，跑到 `Feedback: reached`。

![Nav2 到点](docs/figures/nav-reached.png)

## 用途声明

这个仓库是我自己的**学习记录**——照着论文、官方代码和课程手册一行行读、一行行改出来的，用来证明"我确实亲手做过"，不是做产品。

- **不要拿去赚钱**：不要用于付费代做、课程作业代写、打包售卖、收费培训或以任何形式收费转售（见 [LICENSE](LICENSE) 末尾的 Commons Clause 条款）。
- **欢迎引用**：转载、教学、写文章、自己学着用都没问题，注明出处和本仓库链接即可。
- **别人的东西不是我授权**：课程提供的仿真包（机器人 URDF、世界场景、RViz 配置）版权归课程方，本仓库不分发它们，只放我自己的地图、脚本和说明。

## 30 秒看懂

**做了什么**：在 VMware 虚拟机的 Ubuntu 22.04 上从零搭 ROS 2 Humble + Gazebo Fortress，用 slam_toolbox 建图、Nav2 自主导航。

**能到什么程度**：建出 101×160 格（0.05 m/格，约 5×8 m）的地图；在 RViz 里点一个目标点，Nav2 自己规划并开过去，面板显示 `Feedback: reached`、剩余距离 0.00 m。

**说明书**：[建图导航手册.md](docs/建图导航手册.md) 863 行，从装系统到到点验证，含六个踩过的坑。

## 流程

![导航流程](docs/figures/导航流程.png)

## 截图

**① 建图过程（slam_toolbox + RViz）**：机器人边走边建图。Map 面板显示 `Status: Ok`、101 × 161 格、0.05 m/格；灰色是已探索区域，白点是实时激光点。

![建图过程](docs/figures/ros2-slam-mapping.png)

**② Nav2 导航面板**：`Navigation: active`、`Localization: active`；绿色是全局规划路径，紫色是局部代价地图的膨胀层，红点是激光。

![Nav2 面板](docs/figures/ros2-nav2-panel.png)

**③ 仿真实景（Gazebo Fortress）**：RoboCup Home 的墙体，顶视相机。

![Gazebo 场景](docs/figures/ros2-gazebo-world.png)

> 上面三张是 2026-12-07 在**没有桌面**的环境里用 Xvfb 复跑时抓的：这一轮终点剩 0.00 m，但末段行为树报了 `aborted`，不是每次都能干净收尾。开头那张 `Feedback: reached` 是更早在带桌面的虚拟机里跑通的记录。

## 当前状态

| 环节 | 状态 | 证据 |
|---|---|---|
| 环境搭建 | ✅ | Ubuntu 22.04.5 + Humble + Ignition Fortress 6.18 |
| 建图 | ✅ | 保存 `vm_map_01.pgm`，101 × 160 格，0.05 m/格（约 5 × 8 m） |
| 导航 | ✅ | RViz 发 `2D Goal Pose`，Nav2 规划执行，`Feedback: reached`，剩余 0.00 m（**末段偶发 aborted**，见下方截图说明） |
| 真车 | ❌ | 只在仿真里跑通 |
| 动态障碍 | ❌ | 没做 |

## 项目结构

```
ros2-nav-sim/
├── README.md
├── ROADMAP.md
├── AI_USAGE.md
├── scripts/
│   └── cmd_vel_relay.py        # Nav2 /cmd_vel → 桥接 /controller/cmd_vel
├── assets/
│   ├── vm_map_01.pgm           # 自己建的地图：101×160，0.05 m/格（5.05×8.0 m）
│   └── vm_map_01.yaml          # resolution 0.05，origin [0.0115, -4.01, 0]
└── docs/
    ├── 建图导航手册.md          # 863 行完整手册：装机、启动、踩坑
    ├── 资产说明.md              # 哪些是本仓库的、哪些是课程包里的（不随仓库分发）
    └── figures/            nav-reached / ros2-slam-mapping / ros2-nav2-panel / ros2-gazebo-world / 导航流程
```

⚠️ **clone 下来不能直接跑**：URDF、world、`navigation.launch.py`、RViz 配置来自课程提供的
`robot_gazebo` / `rosorin_description` 两个包，我没有再分发授权，只在
[资产说明.md](docs/资产说明.md) 里记了路径和用途。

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

见 [LICENSE](LICENSE)：MIT + Commons Clause（禁止售卖/商用收费）；课程仿真包版权归课程方。

