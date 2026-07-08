**Volume 04. Embodied AI and Robotics**


# Chapter 10. Path Planning

![](images/image1.png){width="7.268055555555556in" height="7.268055555555556in"}

Path planning is one of the most important capabilities in autonomous robotics because it transforms perception and environmental understanding into purposeful motion. After a robot perceives its surroundings, estimates its position, and builds a map of the world, it must decide how to move from its current state to a desired goal while satisfying safety, efficiency, and physical constraints. The field of path planning studies the algorithms, mathematical models, and decision-making frameworks that enable this process. Within the robotics stack, path planning acts as the bridge between environmental understanding and low-level motion execution.

The chapter begins with **Planning Foundations**, which introduces the fundamental concepts of state spaces, configuration spaces, graph representations, optimization objectives, feasibility constraints, and cost functions. Robots must reason about not only where they are but also where they can safely and efficiently move. Planning foundations provide the theoretical framework that supports all subsequent planning algorithms.

The next section, **Search-Based Planning**, explores classical graph-search approaches such as Dijkstra, A\*, Weighted A\*, D\* Lite, and related methods. These algorithms represent the environment as nodes and edges and search for an optimal or near-optimal path. Search-based planners are widely used because they provide strong guarantees regarding completeness and optimality when operating in structured environments. They remain essential in mobile robots, warehouse automation systems, and autonomous vehicles.

**Sampling-Based Planning** addresses the challenges of planning in high-dimensional spaces where exhaustive search becomes computationally impractical. Algorithms such as Probabilistic Roadmaps (PRM), Rapidly-exploring Random Trees (RRT), RRT\*, and their variants generate samples throughout the configuration space to discover feasible paths. These methods are especially useful for robotic manipulators, humanoid robots, and systems with many degrees of freedom.

The chapter then moves to **Trajectory Optimization**, where the objective is not merely finding a collision-free path but generating smooth, dynamically feasible motions. Optimization techniques minimize costs associated with travel time, energy consumption, acceleration, jerk, safety margins, and control effort. Modern robotic systems frequently employ optimization-based planners to create natural and efficient movements suitable for real-world operation.

**Dynamic Obstacle Avoidance** introduces planning in changing environments. Unlike static maps, real-world environments contain pedestrians, vehicles, animals, and other moving obstacles. Robots must continuously predict future states of the environment and adapt their plans accordingly. Techniques such as velocity obstacles, dynamic window approaches, model predictive control, and predictive collision avoidance become critical for safe navigation.

Finally, **Autonomous Navigation** integrates all planning components into a complete navigation system. Autonomous navigation combines localization, mapping, global planning, local planning, obstacle avoidance, and motion control into a unified framework. The result is a robot capable of operating independently in complex indoor and outdoor environments while continuously adapting to uncertainty and environmental changes.

In modern robotics, path planning is no longer viewed as a standalone module. Instead, it functions as an intelligent decision-making layer that coordinates perception, prediction, control, and learning. As robots become more autonomous and operate in increasingly dynamic environments, planning systems are evolving from deterministic algorithms toward adaptive, learning-based, and world-model-driven approaches capable of reasoning over long horizons and uncertain futures.

---

# How 10_Path_Planning Connects to the Rest of the Volume

Path planning occupies a central position within the entire **Embodied AI and Robotics** volume because it serves as the decision-making mechanism that transforms perception into action. Nearly every chapter before and after it either provides inputs to planning or depends on planning outputs for successful operation.

The connection begins with **Embodied Intelligence** and the **Perception--Action Loop**. Embodied intelligence emphasizes that intelligent behavior emerges through interaction with the physical world. The perception--action loop describes the continuous cycle of sensing, reasoning, acting, and learning. Path planning is the computational process that converts perception into purposeful action, making it a core component of embodied behavior.

Path planning relies heavily on **Robot Perception**. Sensors such as cameras, LiDARs, IMUs, GNSS receivers, and depth sensors provide the environmental information required to identify free space, obstacles, and navigable regions. Without accurate perception, planning algorithms cannot generate reliable paths.

The relationship with **SLAM and Mapping** is particularly strong. Planning algorithms require maps and localization information to determine feasible routes. SLAM systems provide the robot's position and environmental representation, while planning uses this information to compute optimal motion strategies. Mapping effectively answers the question, "Where am I and what does the world look like?" Planning answers, "Where should I go next and how should I get there?"

Path planning is also deeply connected to **Computer Vision**, **Object Detection**, **Object Tracking**, **Segmentation**, and **Depth & 3D Vision**. These perception modules generate semantic and geometric understanding of the environment. Object detection identifies obstacles, tracking predicts their movement, segmentation classifies traversable regions, and 3D vision provides spatial structure. Together they supply the situational awareness required for safe navigation and dynamic obstacle avoidance.

The output of path planning becomes the input to **Robot Control**. Once a path or trajectory is generated, control systems execute the motion using techniques such as PID control, Model Predictive Control, and motion controllers. Planning determines what should be done; control determines how to physically achieve it.

Planning is increasingly integrated with **Reinforcement Learning for Robotics**. Reinforcement learning can improve navigation policies, optimize planning decisions, and learn strategies for uncertain environments. Hybrid systems often combine classical planners with learned policies to achieve both safety and adaptability.

The connection to **World Models** is becoming increasingly important. World models allow robots to predict future environmental states and evaluate potential actions before execution. Planning algorithms can use these predictive models to simulate outcomes, reason about long-term consequences, and make more intelligent decisions under uncertainty.

In **Multi-Agent Robotics**, planning extends beyond a single robot. Multi-robot path planning, task allocation, fleet coordination, and swarm behavior all depend on advanced planning methods capable of handling cooperation, communication, and conflict resolution among multiple agents.

The planning concepts developed in this chapter directly support specialized robotic domains such as **Humanoid Robots**, **Industrial Robotics**, **Autonomous Vehicles**, and **Drones and UAVs**. Each domain applies planning principles differently, but all require route generation, obstacle avoidance, trajectory optimization, and safe motion execution.

Planning also interacts closely with **Edge AI for Robotics**, where real-time planning must operate under limited computational resources. Efficient algorithms and hardware-aware implementations become critical for practical deployment.

Within **Robot Foundation Models** and **Embodied AGI**, planning evolves beyond geometric navigation into high-level reasoning and goal-directed behavior. Future robots will plan not only physical movements but also sequences of tasks, interactions, and long-term objectives. Planning therefore becomes a fundamental component of generalized embodied intelligence.

Finally, **Digital Twins**, **Real-World Deployment**, and **Future of Robotics** rely on planning as an enabling technology. Digital twins provide simulation environments for evaluating planners, deployment chapters address operational challenges of navigation systems, and future robotics research increasingly focuses on integrating planning with foundation models, world models, and embodied AGI architectures. In this sense, path planning sits at the center of the robotics ecosystem, connecting perception, intelligence, learning, control, and real-world autonomy into a unified system capable of purposeful action.

# 10_Path_Planning 개요

경로 계획(Path Planning)은 자율 로봇에서 가장 중요한 핵심 기능 중 하나로, 환경을 인식하고 이해한 결과를 실제 이동 행동으로 변환하는 역할을 수행한다. 로봇이 주변 환경을 인식하고 자신의 위치를 추정하며 지도를 구축한 이후에는 현재 위치에서 목표 지점까지 안전하고 효율적으로 이동할 수 있는 방법을 결정해야 한다. 경로 계획은 이러한 문제를 해결하기 위한 알고리즘, 수학적 모델, 의사결정 체계를 연구하는 분야이다. 로봇 시스템 전체 구조에서 경로 계획은 환경 이해와 실제 움직임 사이를 연결하는 핵심적인 다리 역할을 수행한다.

이 장은 먼저 **Planning Foundations**를 통해 경로 계획의 기본 개념을 소개한다. 여기에는 상태 공간(State Space), 구성 공간(Configuration Space), 그래프 표현(Graph Representation), 비용 함수(Cost Function), 최적화 목표, 그리고 다양한 제약 조건이 포함된다. 로봇은 단순히 현재 위치를 아는 것만이 아니라 어디로 이동할 수 있으며 어떤 경로가 가장 적합한지를 판단해야 한다. 이러한 이론적 기반은 이후에 등장하는 모든 계획 알고리즘의 토대가 된다.

다음으로 **Search-Based Planning**에서는 Dijkstra, A\*, Weighted A\*, D\* Lite와 같은 고전적인 그래프 탐색 기법을 다룬다. 이들 알고리즘은 환경을 노드와 엣지로 표현한 후 최적 또는 준최적 경로를 탐색한다. 이러한 방식은 구조화된 환경에서 완전성과 최적성에 대한 이론적 보장을 제공하기 때문에 물류 로봇, 창고 자동화 시스템, 자율주행 차량 등에서 널리 활용되고 있다.

**Sampling-Based Planning**은 고차원 공간에서 발생하는 경로 계획 문제를 해결하기 위한 접근법을 다룬다. PRM(Probabilistic Roadmap), RRT(Rapidly-exploring Random Tree), RRT\*와 같은 알고리즘은 구성 공간 전체를 탐색하는 대신 무작위 샘플을 생성하여 경로를 찾는다. 이러한 방법은 자유도가 많은 로봇 팔, 휴머노이드 로봇, 복잡한 기구학 구조를 가진 시스템에서 특히 효과적이다.

이후 **Trajectory Optimization**에서는 단순히 충돌 없는 경로를 찾는 수준을 넘어 실제로 부드럽고 동역학적으로 실행 가능한 궤적을 생성하는 방법을 다룬다. 최적화 과정에서는 이동 시간, 에너지 소비, 가속도, 저크(Jerk), 제어 입력, 안전 여유 등을 고려한다. 현대 로봇 시스템은 이러한 최적화 기반 기법을 통해 더욱 자연스럽고 효율적인 움직임을 생성한다.

**Dynamic Obstacle Avoidance**에서는 움직이는 장애물이 존재하는 환경에서의 경로 계획 문제를 다룬다. 현실 세계에는 보행자, 차량, 동물, 다른 로봇과 같은 동적 객체들이 존재한다. 따라서 로봇은 환경의 미래 상태를 예측하고 경로를 지속적으로 수정해야 한다. Velocity Obstacle, Dynamic Window Approach, Model Predictive Control 등의 기법은 이러한 상황에서 충돌을 방지하고 안전한 주행을 가능하게 한다.

마지막으로 **Autonomous Navigation**은 지금까지 다룬 모든 계획 요소를 통합하여 완전한 자율 주행 시스템을 구성한다. 자율 내비게이션은 위치 추정, 지도 생성, 전역 경로 계획, 지역 경로 계획, 장애물 회피, 그리고 모션 제어를 하나의 시스템으로 통합한다. 이를 통해 로봇은 복잡한 실내외 환경에서 사람의 개입 없이 독립적으로 이동할 수 있다.

현대 로봇공학에서 경로 계획은 더 이상 단순한 경로 생성 모듈이 아니다. 오늘날의 계획 시스템은 인지, 예측, 제어, 학습 기능과 긴밀하게 결합된 지능적 의사결정 계층으로 발전하고 있다. 로봇이 더욱 복잡하고 동적인 환경에서 활동하게 됨에 따라, 경로 계획 또한 고정된 알고리즘 중심에서 학습 기반, 세계 모델 기반, 장기 예측 기반의 지능형 계획 시스템으로 진화하고 있다.

---

# 10_Path_Planning이 전체 구조와 연결되는 방식

경로 계획은 『Embodied AI and Robotics』 전체 구조에서 중심축에 해당하는 장이다. 앞선 장들이 제공하는 정보를 활용하여 의사결정을 수행하고, 이후 장들이 실제 행동을 실행할 수 있도록 경로와 움직임을 생성하기 때문이다. 다시 말해 경로 계획은 인지(Perception)와 행동(Action)을 연결하는 핵심 계층이다.

먼저 **Embodied Intelligence**와 **Perception--Action Loop**와 직접 연결된다. 체화 지능은 지능이 물리적 환경과의 상호작용 속에서 형성된다고 설명한다. Perception--Action Loop는 감지, 판단, 행동, 학습의 순환 구조를 의미한다. 경로 계획은 이 순환 과정에서 환경 인식을 실제 행동으로 변환하는 핵심 메커니즘이다.

경로 계획은 **Robot Perception**에 크게 의존한다. 카메라, LiDAR, IMU, GNSS, 깊이 센서 등은 주변 환경의 정보를 수집하며, 계획 알고리즘은 이러한 데이터를 기반으로 장애물, 자유 공간, 이동 가능 영역을 판단한다. 정확한 인식이 없다면 신뢰성 있는 계획 역시 불가능하다.

또한 **SLAM and Mapping**과 매우 밀접한 관계를 가진다. SLAM은 로봇의 위치와 환경 지도를 제공하며, 경로 계획은 이 정보를 이용하여 최적 경로를 계산한다. SLAM이 "나는 어디에 있으며 주변은 어떻게 생겼는가?"를 해결한다면, 경로 계획은 "어디로 가야 하며 어떻게 이동해야 하는가?"를 해결한다.

**Computer Vision**, **Object Detection**, **Object Tracking**, **Segmentation**, **Depth and 3D Vision**과도 강하게 연결된다. 객체 검출은 장애물을 식별하고, 객체 추적은 이동하는 객체의 미래 위치를 예측하며, 세그멘테이션은 주행 가능한 영역을 구분하고, 3차원 비전은 공간 구조를 이해하게 해준다. 이러한 정보들은 모두 경로 계획의 입력으로 사용된다.

경로 계획의 결과는 곧바로 **Robot Control**의 입력이 된다. 계획 시스템이 경로와 궤적을 생성하면 제어 시스템은 PID 제어기, MPC(Model Predictive Control), 모션 제어기 등을 활용하여 이를 실제 구동기로 실행한다. 즉, 계획은 "무엇을 할 것인가"를 결정하고, 제어는 "어떻게 수행할 것인가"를 결정한다.

또한 **Reinforcement Learning for Robotics**와도 깊은 연관성을 가진다. 강화학습은 복잡한 환경에서 더욱 효율적인 경로 선택 전략을 학습할 수 있으며, 최근에는 전통적인 경로 계획 기법과 학습 기반 정책을 결합한 하이브리드 시스템이 활발히 연구되고 있다.

**World Models**와의 연결성은 미래 로봇에서 더욱 중요해지고 있다. 세계 모델은 환경의 미래 상태를 예측하고 행동의 결과를 시뮬레이션할 수 있도록 한다. 이를 통해 로봇은 실제 행동 전에 다양한 시나리오를 가상으로 검토하며 더 나은 경로를 선택할 수 있다.

**Multi-Agent Robotics**에서는 경로 계획이 여러 로봇 간의 협력 문제로 확장된다. 다중 로봇 경로 계획, 작업 할당, 군집 로봇 제어, 플릿 관리 등은 모두 고급 계획 기법에 의존한다.

또한 **Humanoid Robots**, **Industrial Robotics**, **Autonomous Vehicles**, **Drones and UAVs**와 같은 응용 분야에서도 경로 계획은 핵심 기술이다. 이동 방식은 서로 다르지만 모든 자율 시스템은 경로 생성, 장애물 회피, 궤적 최적화, 안전한 이동을 필요로 한다.

**Edge AI for Robotics**에서는 제한된 계산 자원 안에서 실시간으로 계획을 수행해야 하므로 효율적인 알고리즘과 하드웨어 최적화가 중요해진다.

**Robot Foundation Models**와 **Embodied AGI**에서는 경로 계획의 개념이 더욱 확장된다. 미래의 로봇은 단순한 이동 경로뿐만 아니라 작업 순서, 장기 목표, 인간과의 상호작용까지 계획하게 된다. 따라서 계획은 물리적 이동을 넘어 일반화된 지능적 의사결정의 핵심 요소로 발전하게 된다.

마지막으로 **Digital Twins**, **Real World Deployment**, 그리고 **Future of Robotics**는 모두 경로 계획 기술을 기반으로 한다. 디지털 트윈은 계획 알고리즘을 검증하는 가상 환경을 제공하며, 실제 배치 단계에서는 신뢰성과 안전성이 요구된다. 미래 로봇 연구에서는 경로 계획이 세계 모델, 파운데이션 모델, 체화 AGI와 결합하여 더욱 높은 수준의 자율성을 구현하는 핵심 기술로 자리 잡게 될 것이다. 따라서 경로 계획은 로봇 지능 전체를 연결하는 중심 허브이자, 인지·학습·제어·행동을 하나의 자율 시스템으로 통합하는 핵심 축이라고 할 수 있다.

##  

## 10.00 Planning Foundations

![](images/image2.png){width="7.268055555555556in" height="7.268055555555556in"}

Planning is one of the most fundamental capabilities in robotics and embodied artificial intelligence. A robot may possess advanced perception systems, accurate localization algorithms, and powerful control mechanisms, but without planning it cannot transform goals into purposeful actions. Planning provides the decision-making framework that enables a robot to determine how to move from its current state to a desired objective while satisfying safety, efficiency, and operational constraints. It serves as the bridge between understanding the environment and interacting with it in an intelligent manner.

At its core, planning is the process of searching for a sequence of actions that leads from an initial state to a goal state. In robotics, this process is significantly more challenging than in purely digital environments because robots operate in continuous, uncertain, and dynamic physical worlds. The robot must consider not only where it wants to go but also how it can safely and feasibly reach that destination given its physical limitations and environmental conditions.

One of the most important concepts in planning is the notion of a state space. A state represents the complete description of a robot and its environment at a particular moment. Depending on the application, a state may include position, orientation, velocity, sensor information, and even the states of surrounding objects. The collection of all possible states forms the state space. Planning can be viewed as the task of finding a path through this state space that connects the current state to the desired goal state.

Closely related to the state space is the concept of the configuration space, often referred to as C-space. Configuration space represents all possible configurations of a robot while abstracting away unnecessary environmental details. For a mobile robot, the configuration space may consist of its position and heading. For a robotic manipulator, the configuration space may include all joint angles. Configuration space provides a mathematical framework that allows planning algorithms to reason about motion while accounting for robot geometry and collision constraints.

A central challenge in planning is determining which states are valid and which are not. Obstacles within the environment create regions of the configuration space that are inaccessible. These regions are often called obstacle spaces, while the remaining regions are referred to as free spaces. The primary objective of many planning algorithms is to discover a collision-free path through the free space while avoiding all obstacle regions. This transformation from physical obstacles to geometric constraints forms the foundation of modern path planning.

Planning problems are often formulated as optimization problems. Rather than finding any feasible path, robots typically seek paths that minimize a specific cost function. Cost functions may represent travel distance, execution time, energy consumption, risk exposure, terrain difficulty, passenger comfort, or combinations of multiple objectives. The selection of an appropriate cost function plays a critical role in determining robot behavior. Two robots operating in the same environment may generate entirely different paths depending on the optimization criteria they are designed to prioritize.

Another essential aspect of planning is the distinction between global and local planning. Global planning assumes access to a complete map of the environment and attempts to compute an optimal route from start to destination. Local planning focuses on immediate surroundings and continuously adapts to changing conditions. Most practical robotic systems combine both approaches, using global planners to provide strategic guidance and local planners to react to dynamic obstacles and environmental uncertainty.

Robotic planning must also account for kinematic and dynamic constraints. A robot cannot instantly move in any direction or change velocity without limitation. Wheeled robots may have turning radius constraints, aerial vehicles must obey flight dynamics, and robotic manipulators are restricted by joint limits and actuator capabilities. A path that appears geometrically valid may be physically impossible to execute. Consequently, planning systems must consider both geometric feasibility and dynamic feasibility.

Uncertainty represents another major challenge. Sensors are imperfect, maps may contain errors, and environmental conditions can change unexpectedly. Modern planning frameworks therefore incorporate probabilistic reasoning and uncertainty-aware decision making. Rather than assuming perfect knowledge, robots must continuously update their plans as new information becomes available. This capability is particularly important in outdoor environments, autonomous driving, and human-populated spaces.

The representation of the environment is equally important. Planning algorithms may use occupancy grids, topological maps, graph structures, semantic maps, or three-dimensional world models. Each representation provides different trade-offs between computational efficiency, memory usage, and environmental detail. The choice of representation significantly influences planning performance and scalability.

As robotics advances toward embodied intelligence, planning is evolving beyond simple path generation. Modern robots increasingly reason about tasks, goals, human intentions, and future consequences of their actions. Planning is becoming integrated with learning systems, world models, reinforcement learning, and foundation models. Instead of merely answering the question of how to move, future planning systems will answer why an action should be taken, when it should be executed, and what long-term outcomes it may produce.

Planning foundations therefore provide the theoretical and mathematical basis upon which all advanced navigation, motion planning, task planning, and autonomous decision-making systems are built. Whether the robot is a warehouse AMR, an autonomous vehicle, a humanoid robot, a drone, or a future embodied AGI system, effective planning remains one of the essential components that transforms intelligence into purposeful physical action.

---

# 10_00_Planning_Foundations

## 한글 번역

계획(Planning)은 로봇공학과 체화 인공지능(Embodied AI)에서 가장 근본적인 능력 중 하나이다. 로봇이 뛰어난 인식 시스템과 정확한 위치 추정 기술, 그리고 강력한 제어 기능을 갖추고 있더라도 계획 능력이 없다면 목표를 실제 행동으로 변환할 수 없다. 계획은 로봇이 현재 상태에서 원하는 목표 상태까지 안전하고 효율적으로 이동할 수 있도록 의사결정을 수행하는 체계를 제공한다. 즉, 환경을 이해하는 단계와 실제로 환경과 상호작용하는 단계를 연결하는 핵심 역할을 수행한다.

계획의 본질은 초기 상태에서 목표 상태까지 도달하기 위한 행동의 연속을 찾는 과정이다. 그러나 로봇은 디지털 환경이 아닌 연속적이고 불확실하며 끊임없이 변화하는 물리적 세계에서 동작하기 때문에 문제는 훨씬 복잡해진다. 로봇은 단순히 어디로 이동할 것인가뿐만 아니라 자신의 물리적 한계와 환경 조건을 고려하여 어떻게 그곳에 도달할 것인지를 판단해야 한다.

계획 이론에서 가장 중요한 개념 중 하나는 상태 공간(State Space)이다. 상태는 특정 시점에서 로봇과 환경을 완전하게 설명하는 정보의 집합을 의미한다. 응용 분야에 따라 상태는 위치, 자세, 속도, 센서 데이터, 그리고 주변 객체의 상태까지 포함할 수 있다. 가능한 모든 상태의 집합을 상태 공간이라 하며, 계획 문제는 현재 상태에서 목표 상태까지 연결되는 경로를 상태 공간 내에서 찾는 문제로 볼 수 있다.

상태 공간과 밀접하게 연결되는 개념이 구성 공간(Configuration Space, C-Space)이다. 구성 공간은 환경의 세부 정보를 단순화하면서 로봇의 가능한 자세와 위치를 표현한다. 이동 로봇의 경우 위치와 방향이 구성 공간의 요소가 되며, 로봇 팔의 경우 각 관절의 각도가 구성 공간을 구성한다. 구성 공간은 로봇의 형상과 충돌 가능성을 고려하면서 움직임을 계획할 수 있는 수학적 기반을 제공한다.

계획 과정에서 중요한 문제는 어떤 상태가 유효한지 판단하는 것이다. 환경 내의 장애물은 구성 공간에서 접근할 수 없는 영역을 형성한다. 이를 장애물 공간(Obstacle Space)이라고 하며, 이동 가능한 영역은 자유 공간(Free Space)이라고 부른다. 대부분의 경로 계획 알고리즘은 자유 공간 내에서 충돌 없는 경로를 찾는 것을 목표로 한다. 현실의 장애물을 수학적 제약 조건으로 변환하는 과정은 현대 경로 계획의 핵심 개념이다.

계획 문제는 종종 최적화 문제로 표현된다. 단순히 이동 가능한 경로를 찾는 것이 아니라 특정 비용 함수를 최소화하는 경로를 찾는 것이 목표가 된다. 비용 함수는 이동 거리, 이동 시간, 에너지 소비, 위험도, 지형 난이도, 승차감 등 다양한 요소를 포함할 수 있다. 어떤 비용 함수를 선택하느냐에 따라 동일한 환경에서도 서로 다른 경로가 생성될 수 있다.

계획은 전역 계획(Global Planning)과 지역 계획(Local Planning)으로 구분된다. 전역 계획은 전체 지도를 알고 있다고 가정하고 출발지에서 목적지까지의 최적 경로를 계산한다. 반면 지역 계획은 로봇 주변의 상황에 집중하며 환경 변화에 실시간으로 대응한다. 실제 로봇 시스템에서는 두 가지 접근법을 결합하여 사용하며, 전역 계획은 전략적인 방향을 제공하고 지역 계획은 동적 장애물과 예기치 않은 상황에 대응한다.

또한 계획은 로봇의 운동학적(Kinematic) 및 동역학적(Dynamic) 제약을 고려해야 한다. 로봇은 순간적으로 방향을 바꾸거나 무한한 가속도를 낼 수 없다. 바퀴형 로봇은 회전 반경의 제한이 있고, 드론은 비행 역학의 영향을 받으며, 로봇 팔은 관절 범위와 모터 성능에 의해 제한된다. 따라서 기하학적으로 가능한 경로가 실제로는 실행 불가능할 수도 있다. 계획 시스템은 경로의 기하학적 타당성뿐 아니라 물리적 실행 가능성도 함께 고려해야 한다.

불확실성 또한 중요한 문제이다. 센서는 오차를 가지며 지도는 완벽하지 않고 환경은 예측 없이 변화할 수 있다. 따라서 현대 계획 시스템은 확률적 추론과 불확실성 기반 의사결정을 포함한다. 로봇은 완벽한 정보를 가정하는 대신 새로운 정보가 들어올 때마다 계획을 지속적으로 수정해야 한다. 이러한 능력은 특히 실외 자율주행, 자율주행 자동차, 그리고 사람이 많은 환경에서 매우 중요하다.

환경을 표현하는 방식 역시 계획 성능에 큰 영향을 미친다. 점유 격자 지도(Occupancy Grid), 위상 지도(Topological Map), 그래프 구조(Graph Structure), 의미 지도(Semantic Map), 3차원 월드 모델 등 다양한 표현 방식이 사용된다. 각 방식은 계산 효율성, 메모리 사용량, 환경 표현 능력 측면에서 서로 다른 장단점을 가진다.

최근 체화 인공지능의 발전과 함께 계획은 단순한 경로 생성 기능을 넘어 더욱 고차원적인 역할을 수행하고 있다. 현대 로봇은 작업 목표, 인간의 의도, 행동의 미래 결과까지 고려하며 의사결정을 수행한다. 계획은 강화학습, 세계 모델(World Model), 파운데이션 모델(Foundation Model)과 통합되면서 단순히 "어떻게 이동할 것인가"를 넘어 "왜 이동해야 하는가", "언제 행동해야 하는가", "장기적으로 어떤 결과가 발생하는가"를 판단하는 방향으로 발전하고 있다.

결국 Planning Foundations는 모든 자율주행, 모션 계획, 작업 계획, 그리고 자율 의사결정 시스템의 이론적·수학적 기반을 제공한다. 창고용 AMR, 자율주행 자동차, 휴머노이드 로봇, 드론, 미래의 체화 AGI 시스템에 이르기까지 계획은 지능을 실제 물리적 행동으로 전환하는 가장 핵심적인 기술 중 하나로 자리하고 있다.

##  

## 10.01 Search Based Planning

![](images/image3.png){width="7.268055555555556in" height="7.268055555555556in"}

Search-based planning is one of the oldest and most influential approaches in robotics, artificial intelligence, and autonomous navigation. It provides a systematic framework for finding a path from a starting location to a desired destination by exploring a structured representation of the environment. Despite the emergence of modern optimization methods, reinforcement learning, and foundation-model-based planning, search-based planning remains a fundamental component of many real-world robotic systems because of its reliability, interpretability, and strong theoretical guarantees.

At its core, search-based planning formulates navigation as a graph search problem. The environment is represented as a collection of nodes and edges, where nodes correspond to states or locations and edges represent possible transitions between states. The objective is to discover a sequence of connected nodes that leads from the start state to the goal state while minimizing a predefined cost function. This abstraction transforms a complex physical navigation problem into a mathematical search problem that can be solved using well-established algorithms.

The effectiveness of search-based planning depends heavily on how the environment is represented. In mobile robotics, occupancy grids are commonly used to divide the environment into discrete cells. Each cell represents either free space, occupied space, or unknown space. The planner converts these cells into graph structures where neighboring cells become connected nodes. In larger environments, topological maps and hierarchical graphs may be employed to reduce computational complexity while preserving navigational information.

One of the simplest search algorithms is Breadth-First Search (BFS). BFS systematically explores neighboring nodes layer by layer until the goal is found. Because it explores all nodes at the same depth before moving deeper into the graph, BFS guarantees the shortest path when all edge costs are equal. However, BFS becomes computationally expensive in large environments because it explores many unnecessary states.

Depth-First Search (DFS) offers an alternative strategy by exploring as deeply as possible along one branch before backtracking. DFS requires less memory than BFS and can quickly find a solution in some situations. However, it does not guarantee optimality and may become trapped exploring unproductive branches. For robotic navigation, DFS is rarely used as a primary planning algorithm but remains valuable for understanding the foundations of graph search.

A major breakthrough in search-based planning came with the development of Dijkstra's algorithm. Dijkstra introduced a cost-aware search strategy capable of finding the shortest path in weighted graphs. Instead of minimizing the number of transitions, the algorithm minimizes the total accumulated cost. This capability makes it highly useful for robotics applications where different paths may have varying travel distances, energy requirements, or risk levels.

Although Dijkstra's algorithm guarantees optimal solutions, it often explores large portions of the graph. To address this limitation, researchers developed heuristic search methods. The most influential of these is the A\* algorithm. A\* combines the accumulated path cost with a heuristic estimate of the remaining distance to the goal. By intelligently directing the search toward promising regions of the graph, A\* dramatically reduces computation while preserving optimality when the heuristic is admissible.

The success of A\* has led to numerous variants designed for specific applications. Weighted A\* introduces heuristic weighting to trade optimality for faster computation. Anytime A\* rapidly generates an initial solution and then incrementally improves it. Hybrid A\* extends the algorithm to continuous state spaces and vehicle kinematics, making it particularly useful for autonomous vehicles. These variants demonstrate how search-based planning can be adapted to practical robotic requirements.

Real-world environments are often dynamic rather than static. Roads may become blocked, pedestrians may appear unexpectedly, and environmental conditions may change continuously. To handle such situations, incremental search algorithms such as D\* and D\* Lite were developed. These methods efficiently update previously computed paths without recomputing the entire search from scratch. Autonomous vehicles, planetary rovers, and outdoor mobile robots frequently rely on these algorithms to navigate uncertain environments.

Another important concept in search-based planning is the distinction between complete and incomplete algorithms. A complete algorithm guarantees finding a solution if one exists. An optimal algorithm guarantees that the discovered solution is the best according to the chosen cost function. Search-based planners are often valued because many provide both completeness and optimality guarantees, properties that are difficult to achieve in many learning-based approaches.

The computational complexity of graph search remains a significant challenge. As the size of the environment increases, the number of possible states grows rapidly. This phenomenon, commonly known as the curse of dimensionality, can make exhaustive search impractical. Researchers address this issue through hierarchical planning, state abstraction, multi-resolution maps, and heuristic guidance. These techniques enable search-based planning to scale to increasingly large and complex environments.

Search-based planning is deeply integrated with other robotic subsystems. It relies on perception systems to identify obstacles, localization systems to determine the robot's current state, and mapping systems to construct navigable representations of the environment. The generated path is then passed to local planners and motion controllers for execution. As a result, search-based planning serves as a central component within the broader navigation stack.

Modern robotic systems often combine search-based planning with optimization methods and machine learning. Learning algorithms may generate better heuristics, predict environmental changes, or estimate traversal costs. Optimization modules may refine graph-generated paths into smooth trajectories suitable for execution. This integration allows robots to benefit from both the theoretical guarantees of classical planning and the adaptability of modern AI techniques.

In autonomous vehicles, search-based planning is used for route planning, lane selection, and behavior generation. In warehouse robotics, it enables efficient movement among shelves and workstations. In drones, it supports obstacle avoidance and mission planning. In humanoid robotics, it contributes to footstep planning and whole-body motion generation. Across these diverse domains, the fundamental principle remains the same: intelligently searching through a structured representation of possible actions to discover a safe and efficient path toward a desired goal.

As embodied AI continues to evolve, search-based planning remains a cornerstone of intelligent decision-making. While future robots may increasingly rely on world models, foundation models, and learned policies, the principles of graph search, optimal path discovery, and heuristic reasoning continue to provide essential foundations for robust and trustworthy autonomous behavior.

---

# 10_01_Search_Based_Planning

## 한글 번역

탐색 기반 계획(Search-Based Planning)은 로봇공학, 인공지능, 자율주행 분야에서 가장 오래되고 영향력 있는 계획 방법 중 하나이다. 이 접근법은 환경을 구조화된 형태로 표현한 후 출발 지점에서 목표 지점까지의 경로를 체계적으로 탐색하는 방법을 제공한다. 최근에는 최적화 기법, 강화학습, 파운데이션 모델 기반 계획 기법들이 등장했지만, 탐색 기반 계획은 높은 신뢰성, 해석 가능성, 그리고 강력한 이론적 보장 덕분에 여전히 실제 로봇 시스템의 핵심 기술로 사용되고 있다.

탐색 기반 계획의 핵심은 경로 탐색 문제를 그래프 탐색 문제로 변환하는 것이다. 환경은 노드(Node)와 엣지(Edge)로 구성된 그래프로 표현된다. 노드는 특정 위치나 상태를 의미하고, 엣지는 상태 간 이동 가능성을 나타낸다. 계획의 목표는 시작 상태에서 목표 상태까지 연결되는 노드들의 연속을 찾으면서 전체 비용을 최소화하는 것이다. 이러한 추상화는 복잡한 물리적 이동 문제를 수학적으로 다룰 수 있는 탐색 문제로 변환해 준다.

탐색 기반 계획의 성능은 환경 표현 방식에 크게 의존한다. 이동 로봇에서는 점유 격자 지도(Occupancy Grid)가 널리 사용된다. 환경은 작은 셀로 나뉘며 각 셀은 자유 공간, 장애물 공간 또는 미확인 공간으로 표현된다. 이후 계획기는 이 셀들을 그래프 구조로 변환하여 인접한 셀들 사이의 연결 관계를 생성한다. 대규모 환경에서는 위상 지도(Topological Map)나 계층적 그래프(Hierarchical Graph)를 사용하여 계산량을 줄이고 확장성을 확보한다.

가장 기본적인 탐색 알고리즘 중 하나는 너비 우선 탐색(Breadth-First Search, BFS)이다. BFS는 현재 노드의 모든 이웃 노드를 먼저 탐색한 후 점차 탐색 범위를 넓혀 나간다. 모든 이동 비용이 동일할 경우 최단 경로를 보장하지만, 불필요한 상태까지 광범위하게 탐색하기 때문에 큰 환경에서는 계산 비용이 증가한다.

깊이 우선 탐색(Depth-First Search, DFS)은 한 방향으로 가능한 깊게 탐색한 후 되돌아오는 방식이다. 메모리 사용량은 적지만 최적 경로를 보장하지 않으며 비효율적인 경로를 따라 오랜 시간 탐색할 수 있다. 실제 로봇 경로 계획에서는 직접적으로 사용되는 경우가 적지만 그래프 탐색의 기본 원리를 이해하는 데 중요한 역할을 한다.

탐색 기반 계획의 중요한 발전은 Dijkstra 알고리즘의 등장과 함께 이루어졌다. Dijkstra 알고리즘은 가중치가 있는 그래프에서 최소 비용 경로를 찾을 수 있다. 단순히 이동 횟수를 최소화하는 것이 아니라 거리, 에너지, 위험도와 같은 누적 비용을 최소화한다. 따라서 실제 로봇 환경에서 매우 유용하게 활용된다.

그러나 Dijkstra 알고리즘은 최적 해를 보장하는 대신 많은 노드를 탐색해야 하는 단점이 있다. 이를 개선하기 위해 휴리스틱 기반 탐색 기법이 개발되었으며, 그 대표적인 알고리즘이 A\*이다. A\*는 현재까지의 누적 비용과 목표까지의 예상 비용을 동시에 고려한다. 이를 통해 탐색을 목표 방향으로 집중시켜 계산량을 크게 줄일 수 있으며, 적절한 휴리스틱을 사용할 경우 최적성도 유지된다.

A\* 알고리즘은 다양한 변형 알고리즘의 기반이 되었다. Weighted A\*는 탐색 속도를 높이기 위해 휴리스틱의 비중을 증가시킨다. Anytime A\*는 먼저 빠르게 해를 찾고 이후 점진적으로 개선한다. Hybrid A\*는 차량의 운동학적 특성을 고려하여 자율주행 차량과 같은 응용 분야에 활용된다. 이러한 변형들은 실제 로봇 환경의 요구사항에 맞추어 탐색 기반 계획을 확장한 사례들이다.

현실 환경은 정적인 경우보다 동적인 경우가 훨씬 많다. 도로가 갑자기 막히거나 사람이 나타나거나 환경이 변화할 수 있다. 이를 해결하기 위해 D\*와 D\* Lite 같은 증분 탐색 알고리즘이 개발되었다. 이러한 알고리즘은 기존에 계산된 경로를 재활용하면서 변경된 부분만 다시 계산하므로 매우 효율적이다. 자율주행차, 행성 탐사 로버, 실외 이동 로봇 등이 이러한 기법을 활용한다.

탐색 기반 계획에서 중요한 개념 중 하나는 완전성(Completeness)과 최적성(Optimality)이다. 완전성은 해가 존재할 경우 반드시 찾을 수 있음을 의미하며, 최적성은 찾은 해가 비용 함수 기준으로 가장 우수한 해임을 의미한다. 많은 탐색 기반 알고리즘은 이 두 가지 특성을 동시에 제공하기 때문에 높은 신뢰성을 가진다.

그러나 환경이 복잡해질수록 상태 공간의 크기는 기하급수적으로 증가한다. 이를 차원의 저주(Curse of Dimensionality)라고 한다. 상태 수가 증가하면 탐색 비용도 급격히 증가한다. 이를 해결하기 위해 계층적 계획, 상태 추상화, 다중 해상도 지도, 휴리스틱 가이드 기법 등이 사용된다.

탐색 기반 계획은 로봇 시스템의 다른 구성 요소들과 긴밀하게 연결된다. 인식 시스템은 장애물 정보를 제공하고, 위치 추정 시스템은 현재 상태를 제공하며, 지도 생성 시스템은 환경 모델을 구축한다. 계획기가 생성한 경로는 지역 계획기(Local Planner)와 제어기(Control System)로 전달되어 실제 움직임으로 실행된다. 따라서 탐색 기반 계획은 전체 내비게이션 스택의 중심적인 역할을 수행한다.

최근에는 탐색 기반 계획과 기계학습, 최적화 기법이 결합되는 방향으로 발전하고 있다. 학습 모델은 더 좋은 휴리스틱을 제공하거나 환경 변화를 예측할 수 있으며, 최적화 모듈은 탐색 결과를 부드러운 궤적으로 변환한다. 이를 통해 전통적 계획 기법의 안정성과 현대 AI의 적응성을 동시에 활용할 수 있다.

자율주행 자동차에서는 경로 생성과 차선 선택에 활용되며, 물류 로봇에서는 창고 내 최적 이동 경로를 계산한다. 드론은 장애물 회피와 임무 계획에 사용하고, 휴머노이드 로봇은 보행 계획과 전신 동작 생성에 활용한다. 응용 분야는 다르지만 공통된 목표는 구조화된 상태 공간을 효율적으로 탐색하여 안전하고 효율적인 행동 경로를 찾는 것이다.

체화 인공지능이 발전함에 따라 미래의 로봇은 세계 모델, 파운데이션 모델, 학습 기반 정책을 더욱 많이 활용하게 될 것이다. 그럼에도 불구하고 그래프 탐색, 최적 경로 발견, 휴리스틱 추론이라는 탐색 기반 계획의 핵심 원리는 앞으로도 신뢰성 높은 자율 의사결정을 위한 중요한 기반 기술로 남게 될 것이다.

##  

## 10.02 Sampling Based Planning

![](images/image4.png){width="7.268055555555556in" height="7.268055555555556in"}

Sampling-based planning is one of the most important motion-planning paradigms in modern robotics. Unlike classical search-based planning methods that explicitly construct and search a graph over a discretized representation of the environment, sampling-based planning operates directly in high-dimensional configuration spaces by generating representative samples. This approach allows robots to efficiently solve complex motion-planning problems that would otherwise become computationally intractable using traditional graph-search techniques.

The motivation behind sampling-based planning arises from the curse of dimensionality. As robotic systems become more sophisticated, the number of variables required to describe their state increases dramatically. A mobile robot may require only a few dimensions to represent position and orientation, but a robotic manipulator with six or seven joints, a humanoid robot with dozens of degrees of freedom, or a mobile manipulator combining locomotion and manipulation can require extremely high-dimensional configuration spaces. In such environments, exhaustive graph construction becomes prohibitively expensive in both memory and computation.

Sampling-based planning addresses this challenge by avoiding the explicit construction of the entire configuration space. Instead, it generates samples within the free space and incrementally explores feasible regions. The planner focuses computational effort only on areas relevant to finding a solution, making it highly scalable for complex robotic systems. This characteristic has made sampling-based methods a cornerstone of robot motion planning, manipulation planning, humanoid locomotion, autonomous vehicles, and aerial robotics.

At the foundation of sampling-based planning lies the concept of configuration space, often referred to as C-space. Every point in the configuration space represents a valid robot configuration. Obstacles in the physical environment are transformed into forbidden regions within the configuration space. The planner's task becomes finding a continuous path through the free regions of the configuration space while avoiding collisions. Because configuration spaces can have extremely high dimensions, direct representation is often impossible. Sampling provides a practical alternative for exploring these spaces.

One of the earliest and most influential sampling-based planning algorithms is the Probabilistic Roadmap Method (PRM). PRM operates in two stages. During the construction phase, random samples are generated throughout the free configuration space. Nearby samples are connected whenever a collision-free local path exists between them. The resulting graph forms a roadmap that captures the connectivity of the environment. During the query phase, the start and goal configurations are connected to the roadmap, and graph search algorithms are used to find a feasible route. PRM is particularly effective in static environments where multiple planning queries must be solved repeatedly.

A major advancement in sampling-based planning came with the development of Rapidly-exploring Random Trees (RRT). Unlike PRM, which constructs a global roadmap, RRT incrementally grows a tree from the starting configuration. At each iteration, a random sample is generated, and the tree expands toward that sample. This strategy naturally drives exploration into previously unexplored regions of the configuration space. RRT is highly effective in high-dimensional problems and can quickly find feasible paths even in complex environments.

The success of RRT led to numerous improvements and variants. One of the most significant is RRT\*, which introduces asymptotic optimality. While standard RRT focuses on quickly finding any feasible solution, RRT\* continuously rewires the tree to improve path quality as more samples are added. Over time, the solution converges toward the optimal path. This capability bridges the gap between computational efficiency and path optimality.

Another important extension is Informed RRT\*, which focuses sampling efforts on regions that are likely to improve the current solution. By reducing unnecessary exploration, Informed RRT\* significantly accelerates convergence toward high-quality paths. Similar approaches include BIT\* (Batch Informed Trees), FMT\* (Fast Marching Trees), and other hybrid algorithms that combine graph-search concepts with sampling strategies.

Sampling strategies themselves play a crucial role in planner performance. Uniform random sampling is the simplest approach, but it may waste computational resources exploring irrelevant regions. Researchers have therefore developed goal-biased sampling, obstacle-based sampling, bridge sampling, Gaussian sampling, and learning-guided sampling methods. These techniques increase the likelihood of discovering feasible paths in challenging environments such as narrow passages and cluttered spaces.

Collision detection represents one of the most computationally intensive components of sampling-based planning. Every sampled configuration and candidate connection must be verified for safety. Efficient collision-checking algorithms, spatial indexing structures, and geometric representations are therefore essential for practical implementations. In many applications, collision checking dominates total planning time.

An important characteristic of sampling-based planning is probabilistic completeness. Unlike exhaustive search methods that guarantee finding a solution if one exists, sampling-based planners provide probabilistic guarantees. As the number of samples increases, the probability of discovering a valid solution approaches one. Although this does not provide absolute certainty, it offers a practical balance between computational efficiency and reliability.

Modern sampling-based planning increasingly incorporates optimization and dynamics. Traditional methods focus primarily on geometric feasibility, but real robots must obey velocity limits, acceleration constraints, actuator capabilities, and dynamic stability requirements. Kinodynamic planning extends sampling-based methods to account for both kinematic and dynamic constraints simultaneously. This extension is particularly important for autonomous vehicles, drones, humanoid robots, and high-speed mobile platforms.

Sampling-based planning also plays a critical role in manipulation robotics. Robotic arms operating in cluttered environments must generate collision-free motions while satisfying joint limits and task constraints. Sampling-based planners can efficiently explore the high-dimensional joint space and generate feasible trajectories for grasping, assembly, welding, and pick-and-place operations. Industrial robotics platforms frequently employ PRM and RRT variants for motion planning tasks.

In autonomous driving, sampling-based methods are used for trajectory generation, lane-change planning, parking maneuvers, and obstacle avoidance. In aerial robotics, they support flight-path generation through complex three-dimensional environments. In humanoid robotics, they assist with footstep planning, whole-body motion planning, and balance-aware navigation. These diverse applications demonstrate the versatility of the sampling-based paradigm.

The integration of machine learning has opened new directions for sampling-based planning. Learning-based methods can predict promising sampling regions, estimate path costs, identify obstacle structures, and generate planning heuristics. Neural networks can guide sampling toward feasible solutions more efficiently than purely random exploration. As a result, hybrid systems combining sampling-based planning with artificial intelligence are becoming increasingly common.

Sampling-based planning is also closely related to digital twins and simulation environments. Modern robot development platforms such as simulation-based training systems, synthetic-data generators, and virtual testing environments frequently employ sampling-based planners to evaluate robot behaviors under diverse scenarios. These planners provide an efficient mechanism for exploring large action spaces and validating robot capabilities before deployment.

As robotics moves toward embodied AI and robot foundation models, sampling-based planning remains a vital component of autonomous decision-making. Even when high-level policies are generated by learning systems, robots must still compute safe and physically feasible motions in the real world. Sampling-based planners provide the mechanism for transforming abstract goals into executable trajectories. Their ability to operate efficiently in high-dimensional spaces ensures that they will continue to play a central role in the future of robotics, autonomous systems, and embodied intelligence.

---

# 10_02_Sampling_Based_Planning

## 한글 번역

샘플링 기반 계획(Sampling-Based Planning)은 현대 로봇공학에서 가장 중요한 모션 계획 기법 중 하나이다. 전통적인 탐색 기반 계획이 환경을 격자나 그래프로 표현한 후 탐색을 수행하는 방식이라면, 샘플링 기반 계획은 고차원 구성 공간(Configuration Space)에서 대표적인 샘플들을 생성하여 경로를 찾는다. 이러한 접근법은 기존 그래프 기반 방법으로는 계산이 어려운 복잡한 로봇 문제를 효율적으로 해결할 수 있도록 해준다.

샘플링 기반 계획이 등장한 가장 큰 이유는 차원의 저주(Curse of Dimensionality) 때문이다. 단순한 이동 로봇은 위치와 방향 정도만 고려하면 되지만, 다관절 로봇 팔이나 휴머노이드 로봇은 수십 개의 자유도(Degree of Freedom)를 가진다. 상태 공간의 차원이 증가할수록 모든 상태를 명시적으로 표현하고 탐색하는 것은 현실적으로 불가능해진다. 샘플링 기반 계획은 전체 공간을 구축하는 대신 필요한 영역만 탐색함으로써 이러한 문제를 해결한다.

이 접근법의 핵심은 구성 공간(C-Space) 개념에 있다. 구성 공간의 각 점은 로봇의 하나의 자세를 의미한다. 현실 환경의 장애물은 구성 공간 내에서 접근 불가능한 영역으로 변환된다. 따라서 계획 문제는 자유 공간(Free Space) 내에서 충돌 없이 시작 상태와 목표 상태를 연결하는 경로를 찾는 문제로 바뀐다. 그러나 구성 공간이 매우 크기 때문에 이를 직접 표현하는 것은 어렵고, 대신 샘플을 생성하여 탐색한다.

가장 대표적인 초기 알고리즘은 확률적 로드맵(PRM, Probabilistic Roadmap Method)이다. PRM은 먼저 자유 공간 전체에 무작위 샘플을 생성한다. 이후 서로 가까운 샘플들을 충돌 없이 연결할 수 있는 경우 연결하여 하나의 그래프를 만든다. 이 그래프가 로드맵 역할을 수행한다. 시작점과 목표점을 로드맵에 연결한 뒤 그래프 탐색 알고리즘을 사용하여 경로를 찾는다. PRM은 동일한 환경에서 여러 번 경로를 계산해야 하는 정적 환경에 특히 적합하다.

이후 등장한 Rapidly-exploring Random Tree(RRT)는 샘플링 기반 계획의 발전을 이끈 대표적인 알고리즘이다. RRT는 시작점에서 트리를 성장시키며 탐색을 수행한다. 매 반복마다 무작위 샘플을 생성하고, 현재 트리에서 가장 가까운 노드를 찾아 샘플 방향으로 확장한다. 이러한 방식은 탐색되지 않은 영역으로 자연스럽게 확장되는 특성을 가지며, 고차원 공간에서도 빠르게 해를 찾을 수 있다.

RRT의 성공 이후 다양한 변형 알고리즘이 개발되었다. 그중 가장 중요한 것이 RRT\*이다. 일반적인 RRT는 가능한 경로를 빠르게 찾는 데 집중하지만, RRT\*는 새로운 샘플이 추가될 때마다 기존 연결을 재구성하여 경로 품질을 지속적으로 향상시킨다. 샘플 수가 증가할수록 최적 경로에 수렴하는 특성을 가진다.

Informed RRT\*는 현재까지 발견된 최적 경로보다 더 나은 해가 존재할 가능성이 높은 영역에만 샘플링을 집중한다. 이를 통해 불필요한 탐색을 줄이고 최적해 수렴 속도를 높인다. 이외에도 BIT\*, FMT\* 등 다양한 알고리즘들이 그래프 탐색과 샘플링 기법을 결합하여 발전해 왔다.

샘플링 방식 자체도 성능에 큰 영향을 미친다. 가장 기본적인 균등 무작위 샘플링은 구현이 간단하지만 비효율적일 수 있다. 이를 개선하기 위해 목표 지향 샘플링(Goal-Biased Sampling), 장애물 기반 샘플링(Obstacle-Based Sampling), 브리지 샘플링(Bridge Sampling), 가우시안 샘플링(Gaussian Sampling), 그리고 학습 기반 샘플링 등이 개발되었다. 이러한 방법들은 좁은 통로나 복잡한 장애물 환경에서 경로를 더 효과적으로 찾도록 도와준다.

충돌 검사는 샘플링 기반 계획에서 가장 많은 계산량을 요구하는 부분 중 하나이다. 생성된 샘플과 연결 경로가 실제로 안전한지 확인해야 하기 때문이다. 따라서 효율적인 충돌 검사 알고리즘과 공간 인덱싱 기법은 전체 계획 성능에 매우 큰 영향을 미친다.

샘플링 기반 계획의 중요한 특징 중 하나는 확률적 완전성(Probabilistic Completeness)이다. 전통적인 탐색 알고리즘처럼 해를 반드시 찾는다는 보장은 없지만, 샘플 수가 증가할수록 해를 발견할 확률이 1에 가까워진다. 이는 계산 효율성과 실용성을 고려했을 때 매우 현실적인 특성이다.

최근에는 단순한 기하학적 경로 생성에서 벗어나 운동학과 동역학을 고려하는 방향으로 발전하고 있다. 실제 로봇은 속도 제한, 가속도 제한, 모터 출력, 안정성 조건 등을 만족해야 한다. 이를 반영한 Kinodynamic Planning은 운동학적 제약과 동역학적 제약을 동시에 고려하며, 자율주행차, 드론, 휴머노이드 로봇 등에서 중요한 역할을 수행한다.

샘플링 기반 계획은 로봇 매니퓰레이션에서도 매우 중요한 기술이다. 로봇 팔은 복잡한 환경에서 관절 제한을 만족하면서 충돌 없이 움직여야 한다. 샘플링 기반 알고리즘은 이러한 고차원 관절 공간을 효과적으로 탐색하여 집기, 조립, 용접, 피킹 작업을 위한 경로를 생성한다.

자율주행차에서는 차선 변경, 주차, 장애물 회피, 궤적 생성 등에 활용된다. 드론은 복잡한 3차원 공간에서 비행 경로를 생성하며, 휴머노이드 로봇은 보행 계획과 전신 동작 생성에 활용한다. 이러한 다양한 응용 분야는 샘플링 기반 계획의 범용성과 확장성을 보여준다.

최근에는 인공지능과의 융합도 활발히 진행되고 있다. 기계학습 모델은 유망한 샘플링 영역을 예측하거나 비용 함수를 추정하고, 장애물 구조를 이해하여 탐색을 가속화할 수 있다. 신경망이 샘플링 과정을 가이드함으로써 무작위 탐색보다 훨씬 효율적인 계획이 가능해지고 있다.

또한 샘플링 기반 계획은 디지털 트윈과 시뮬레이션 환경에서도 핵심 기술로 사용된다. 가상 환경에서 다양한 시나리오를 생성하고 검증하는 과정에서 대규모 행동 공간을 효율적으로 탐색할 수 있기 때문이다. 이를 통해 실제 배치 전에 로봇의 성능을 충분히 검증할 수 있다.

체화 인공지능과 로봇 파운데이션 모델 시대가 도래하더라도 샘플링 기반 계획의 중요성은 유지될 것이다. 고수준 의사결정이 학습 기반 모델에 의해 생성되더라도 실제 세계에서 안전하고 실행 가능한 움직임을 생성하는 과정은 여전히 필요하다. 샘플링 기반 계획은 추상적인 목표를 실제 실행 가능한 궤적으로 변환하는 핵심 기술이며, 고차원 공간에서도 효율적으로 동작할 수 있다는 장점 덕분에 미래 로봇공학과 자율 시스템의 핵심 구성 요소로 계속 활용될 것이다.

##  

## 10.03 Trajectory Optimization

![](images/image5.png){width="7.268055555555556in" height="7.268055555555556in"}

Trajectory optimization is one of the most important technologies in modern robotics because it transforms a feasible path into a physically executable, efficient, and smooth motion. While path planning algorithms focus on finding a collision-free route from a start location to a goal location, trajectory optimization determines exactly how the robot should move along that route over time. It considers kinematic constraints, dynamic limitations, energy consumption, safety requirements, comfort metrics, and task objectives simultaneously. As a result, trajectory optimization serves as the critical bridge between high-level planning and low-level control.

In robotics, a path and a trajectory are fundamentally different concepts. A path describes a geometric route through space without considering time. It specifies where the robot should move but not when or how quickly it should move. A trajectory, on the other hand, includes temporal information and defines the complete evolution of the robot\'s state over time. Position, velocity, acceleration, orientation, and control inputs are all incorporated into the trajectory representation. Therefore, a valid path may not necessarily correspond to a feasible trajectory if the robot cannot physically execute the required motion.

The primary goal of trajectory optimization is to identify a motion sequence that satisfies all constraints while minimizing a specified objective function. This objective function may represent travel time, energy consumption, actuator effort, passenger comfort, safety margins, path smoothness, or combinations of multiple objectives. The optimization process searches among countless possible trajectories and selects the one that best balances these competing requirements.

One of the key motivations for trajectory optimization is smoothness. Robots operating in real-world environments must avoid abrupt changes in velocity, acceleration, and steering commands. Sudden motions can reduce stability, increase energy consumption, generate excessive mechanical stress, and create uncomfortable experiences for humans. Consequently, optimization algorithms often minimize quantities such as acceleration, jerk, and control effort to generate natural and efficient motions.

Trajectory optimization is closely related to robot kinematics. Every robotic system possesses physical limitations that constrain how it can move. Mobile robots may have minimum turning radii, robotic manipulators are restricted by joint limits, and aerial vehicles must satisfy flight dynamics constraints. Optimization algorithms ensure that generated trajectories remain within these allowable operating boundaries. This process guarantees that planned motions are not only mathematically valid but also physically realizable.

Beyond kinematics, trajectory optimization must also consider robot dynamics. Dynamic constraints describe how forces, torques, mass distributions, inertia, friction, and actuator characteristics influence motion. A trajectory that appears feasible from a geometric perspective may become impossible when dynamic effects are considered. For example, a vehicle may be unable to execute a sharp turn at high speed due to tire friction limits. Trajectory optimization explicitly incorporates these physical realities into the planning process.

The mathematical formulation of trajectory optimization typically involves decision variables, constraints, and objective functions. Decision variables may include positions, velocities, accelerations, control inputs, or timing parameters. Constraints define allowable system behavior, including collision avoidance, velocity limits, acceleration limits, actuator capabilities, and environmental restrictions. The objective function quantifies the quality of a candidate solution. The optimizer searches for decision variables that minimize the objective while satisfying all constraints.

Optimization problems can be classified into several categories. Linear programming is used when objectives and constraints are linear. Quadratic programming is particularly common in robotics because many motion-planning problems can be expressed using quadratic cost functions. Nonlinear programming is required when dealing with realistic robot dynamics and complex environments. Convex optimization offers desirable guarantees regarding global optimality, while non-convex optimization often provides greater modeling flexibility but introduces additional computational challenges.

One of the most influential approaches in robotics is Model Predictive Control (MPC). MPC repeatedly solves a trajectory optimization problem over a finite prediction horizon while continuously updating the solution based on new sensor information. This receding-horizon strategy enables robots to react to changing environments while maintaining optimal behavior. Autonomous vehicles, drones, industrial robots, and mobile service robots frequently rely on MPC for real-time trajectory generation and control.

Trajectory optimization also plays a central role in autonomous driving. Self-driving vehicles must continuously generate trajectories that satisfy road geometry, traffic regulations, passenger comfort requirements, and collision avoidance constraints. The optimization process balances safety and efficiency while predicting the behavior of surrounding vehicles and pedestrians. Similar challenges arise in mobile robotics, where robots must navigate crowded environments while maintaining smooth and safe motion.

In robotic manipulation, trajectory optimization determines how robot arms move between grasping and placement positions. Rather than simply finding a collision-free path, the optimizer generates motions that minimize energy consumption, reduce execution time, avoid singularities, and satisfy task-specific requirements. This capability is particularly important in industrial automation, assembly operations, and precision manufacturing.

Humanoid robots present additional complexity because they must maintain balance while executing coordinated whole-body motions. Trajectory optimization is used to generate walking patterns, footstep sequences, posture adjustments, and manipulation behaviors. The optimizer simultaneously considers stability constraints, contact forces, center-of-mass dynamics, and environmental interactions. Without optimization, many complex humanoid behaviors would be impossible to achieve reliably.

Aerial robotics also depends heavily on trajectory optimization. Drones operating in cluttered environments must generate collision-free flight trajectories while respecting aerodynamic limits and battery constraints. Aggressive maneuvers, autonomous inspection missions, and drone racing applications all require highly optimized trajectories that maximize performance while maintaining safety.

Modern trajectory optimization increasingly incorporates uncertainty. Real-world environments are rarely perfectly known, and sensors inevitably contain noise and estimation errors. Robust optimization methods explicitly account for uncertainty by generating solutions that remain safe under a range of possible conditions. Stochastic optimization techniques extend this concept by modeling uncertainty probabilistically and optimizing expected performance.

The integration of machine learning is opening new directions for trajectory optimization. Neural networks can predict good initial solutions, estimate cost functions, identify dynamic obstacles, and accelerate optimization convergence. Learning-based methods are particularly valuable when solving large-scale optimization problems in real time. Hybrid systems that combine optimization with learning are becoming increasingly common in advanced robotic platforms.

Trajectory optimization is also closely connected to digital twins and simulation environments. Before deployment in the physical world, robots can evaluate thousands of optimized trajectories in simulation. This capability allows engineers to validate safety, performance, robustness, and efficiency while reducing development costs. Digital twins provide a realistic environment in which optimization algorithms can be tested and refined before field operation.

As robotics advances toward embodied intelligence, trajectory optimization is evolving from a motion-generation tool into a broader decision-making framework. Future systems will optimize not only physical movements but also task execution strategies, resource allocation, multi-agent coordination, and long-term objectives. World models, robot foundation models, and embodied AI architectures will increasingly interact with optimization frameworks to generate intelligent behaviors that are both goal-directed and physically feasible.

Ultimately, trajectory optimization represents the process of transforming abstract goals into executable actions. It ensures that robotic systems move safely, efficiently, smoothly, and intelligently within the constraints imposed by the physical world. Whether applied to autonomous vehicles, drones, industrial robots, humanoids, or future embodied AGI systems, trajectory optimization remains one of the foundational technologies enabling autonomous behavior.

---

# 10_03_Trajectory_Optimization

## 한글 번역

궤적 최적화(Trajectory Optimization)는 현대 로봇공학에서 가장 중요한 기술 중 하나로, 단순히 이동 가능한 경로를 실제로 실행 가능한 움직임으로 변환하는 역할을 수행한다. 경로 계획(Path Planning)이 시작 위치에서 목표 위치까지 충돌 없는 경로를 찾는 데 집중한다면, 궤적 최적화는 그 경로를 따라 로봇이 시간에 따라 어떻게 움직여야 하는지를 결정한다. 이 과정에서 운동학적 제약, 동역학적 한계, 에너지 소비, 안전성, 승차감, 작업 목표 등을 동시에 고려한다. 따라서 궤적 최적화는 고수준 계획과 저수준 제어를 연결하는 핵심 기술이라고 할 수 있다.

로봇공학에서 경로(Path)와 궤적(Trajectory)은 서로 다른 개념이다. 경로는 시간 정보를 포함하지 않는 공간상의 이동 경로를 의미한다. 즉, 어디로 이동해야 하는지를 정의하지만 언제, 얼마나 빠르게 이동해야 하는지는 정의하지 않는다. 반면 궤적은 시간 정보를 포함하며 로봇 상태가 시간에 따라 어떻게 변화하는지를 정의한다. 위치, 속도, 가속도, 자세, 제어 입력 등이 모두 포함된다. 따라서 기하학적으로 유효한 경로라도 로봇이 실제로 수행할 수 없는 경우가 발생할 수 있으며, 이를 해결하는 것이 궤적 최적화의 역할이다.

궤적 최적화의 주요 목표는 모든 제약 조건을 만족하면서 특정 목적 함수를 최소화하는 움직임을 찾는 것이다. 목적 함수는 이동 시간, 에너지 소비, 모터 부하, 승차감, 안전 거리, 경로 부드러움 등을 나타낼 수 있다. 최적화 과정은 수많은 가능한 움직임 중에서 가장 적절한 해를 선택하며, 여러 목표 간의 균형을 유지한다.

궤적 최적화가 필요한 가장 큰 이유 중 하나는 움직임의 부드러움 때문이다. 실제 환경에서 로봇은 갑작스러운 속도 변화나 급격한 방향 전환을 피해야 한다. 이러한 급격한 움직임은 안정성을 저하시킬 뿐 아니라 에너지 소비를 증가시키고 기계적 마모를 유발하며 사람에게 불편함을 줄 수 있다. 따라서 최적화 과정에서는 가속도, 저크(Jerk), 제어 입력 등을 최소화하여 자연스럽고 효율적인 움직임을 생성한다.

궤적 최적화는 로봇의 운동학(Kinematics)과 밀접한 관련이 있다. 모든 로봇은 이동 가능한 범위와 물리적 한계를 가진다. 이동 로봇은 최소 회전 반경이 존재하고, 로봇 팔은 관절 범위에 제한이 있으며, 드론은 비행 자세에 대한 제약을 가진다. 최적화 알고리즘은 이러한 제약 조건을 만족하는 움직임만을 생성한다. 이를 통해 계산상 가능할 뿐 아니라 실제로도 수행 가능한 궤적을 얻을 수 있다.

동역학(Dynamics)은 더욱 중요한 요소이다. 동역학은 질량, 관성, 힘, 토크, 마찰, 모터 특성 등이 움직임에 미치는 영향을 설명한다. 기하학적으로는 가능한 움직임이라도 실제 힘과 토크를 고려하면 실행이 불가능할 수 있다. 예를 들어 차량은 높은 속도에서 급회전을 수행할 수 없으며, 드론은 추진력 한계를 초과할 수 없다. 궤적 최적화는 이러한 물리적 현실을 수학적으로 반영한다.

수학적으로 궤적 최적화는 의사결정 변수(Decision Variables), 제약 조건(Constraints), 목적 함수(Objective Function)로 구성된다. 의사결정 변수는 위치, 속도, 가속도, 제어 입력, 시간 변수 등을 포함한다. 제약 조건은 충돌 회피, 속도 제한, 가속도 제한, 액추에이터 한계, 환경 규칙 등을 정의한다. 목적 함수는 특정 궤적의 품질을 평가하며, 최적화기는 이를 최소화하는 해를 찾는다.

최적화 문제는 다양한 형태로 분류된다. 선형 계획법은 목적 함수와 제약 조건이 모두 선형일 때 사용된다. 이차 계획법(Quadratic Programming)은 로봇 제어 분야에서 매우 널리 사용되며, 많은 움직임 문제가 이차 비용 함수로 표현될 수 있다. 비선형 계획법은 복잡한 동역학과 실제 환경을 모델링할 때 필요하다. 볼록 최적화는 전역 최적해를 보장하는 장점이 있으며, 비볼록 최적화는 표현력이 높지만 계산이 더 어렵다.

로봇공학에서 가장 영향력 있는 궤적 최적화 기법 중 하나는 모델 예측 제어(Model Predictive Control, MPC)이다. MPC는 일정한 예측 구간 동안 최적화 문제를 반복적으로 해결하며 센서 데이터를 이용해 지속적으로 계획을 갱신한다. 이러한 방식은 변화하는 환경에 대응하면서도 최적에 가까운 행동을 유지할 수 있도록 해준다. 자율주행차, 드론, 산업용 로봇, 서비스 로봇 등이 MPC를 광범위하게 활용하고 있다.

자율주행 분야에서 궤적 최적화는 필수적인 기술이다. 차량은 도로 구조, 교통 규칙, 승차감, 안전성, 충돌 회피를 모두 고려하여 궤적을 생성해야 한다. 최적화 과정은 효율성과 안전성 사이의 균형을 유지하면서 주변 차량과 보행자의 움직임도 예측한다.

로봇 매니퓰레이션 분야에서는 로봇 팔이 집기 위치와 배치 위치 사이를 이동할 때 궤적 최적화가 활용된다. 단순한 충돌 회피를 넘어 에너지 소비를 줄이고 작업 시간을 최소화하며 특이점(Singularity)을 회피하는 움직임을 생성한다. 이는 산업 자동화와 정밀 제조에서 매우 중요한 역할을 수행한다.

휴머노이드 로봇은 더욱 복잡한 문제를 가진다. 보행 중 균형을 유지해야 하며 전신의 움직임을 동시에 제어해야 한다. 궤적 최적화는 보행 패턴, 발 디딤 위치, 자세 조정, 물체 조작 동작을 생성한다. 이 과정에서 무게 중심, 접촉력, 안정성 제약 등이 동시에 고려된다.

드론과 같은 항공 로봇 역시 궤적 최적화에 크게 의존한다. 복잡한 3차원 환경에서 충돌을 피하면서도 공기역학적 제약과 배터리 한계를 고려해야 한다. 고속 기동, 자율 점검, 드론 레이싱과 같은 응용에서는 매우 정교한 최적화가 필요하다.

최근에는 불확실성을 고려하는 방향으로 발전하고 있다. 실제 환경은 완벽하게 알려져 있지 않으며 센서 데이터에도 오차가 존재한다. 강건 최적화(Robust Optimization)는 다양한 환경 변화에도 안전한 해를 생성하며, 확률적 최적화(Stochastic Optimization)는 불확실성을 확률적으로 모델링하여 기대 성능을 최대화한다.

기계학습과의 융합도 빠르게 진행되고 있다. 신경망은 초기 해를 예측하거나 비용 함수를 추정하고, 동적 장애물을 예측하여 최적화 속도를 향상시킬 수 있다. 특히 대규모 최적화 문제를 실시간으로 해결해야 하는 경우 학습 기반 접근법은 매우 유용하다.

궤적 최적화는 디지털 트윈과 시뮬레이션 환경에서도 핵심 역할을 수행한다. 실제 배치 전에 수천 개의 궤적을 가상 환경에서 검증할 수 있기 때문이다. 이를 통해 안전성, 성능, 에너지 효율성, 강건성을 사전에 확인할 수 있으며 개발 비용도 크게 줄일 수 있다.

체화 인공지능 시대가 도래함에 따라 궤적 최적화는 단순한 움직임 생성 기술을 넘어 종합적인 의사결정 프레임워크로 발전하고 있다. 미래의 시스템은 이동뿐 아니라 작업 수행 순서, 자원 활용, 다중 로봇 협업, 장기 목표까지 최적화하게 될 것이다. 세계 모델(World Model), 로봇 파운데이션 모델(Robot Foundation Model), 체화 AI 아키텍처와 결합되면서 더욱 지능적인 행동 생성 기술로 진화할 것으로 기대된다.

결국 궤적 최적화는 추상적인 목표를 실제 실행 가능한 행동으로 변환하는 과정이다. 이는 로봇이 물리 세계의 제약을 준수하면서도 안전하고 효율적이며 부드럽고 지능적으로 움직일 수 있도록 보장한다. 자율주행차, 드론, 산업용 로봇, 휴머노이드, 그리고 미래의 체화 AGI 시스템에 이르기까지 궤적 최적화는 자율성을 가능하게 하는 핵심 기반 기술로 계속해서 중요한 역할을 수행할 것이다.

##  

## 10.04 Dynamic Obstacle Avoidance

![](images/image6.png){width="7.268055555555556in" height="7.268055555555556in"}

Dynamic Obstacle Avoidance is one of the most critical capabilities in autonomous robotics because real-world environments are rarely static. Unlike classical path planning, which assumes that obstacles remain fixed, dynamic obstacle avoidance requires a robot to continuously perceive, predict, and react to moving objects while maintaining safety, efficiency, and mission objectives. Whether the robot operates in a warehouse, factory, hospital, airport, city street, campus, or outdoor industrial site, it must navigate through environments where humans, vehicles, animals, and other robots are constantly changing positions. As autonomous systems move from controlled environments into open-world settings, dynamic obstacle avoidance becomes a fundamental requirement for reliable deployment. The topic appears as a core component of Path Planning within the Embodied AI and Robotics framework.

The challenge of dynamic obstacle avoidance arises because motion planning can no longer be treated as a one-time computation. In a static environment, a robot may calculate a collision-free path and follow it until reaching its destination. However, when obstacles move unpredictably, the planned trajectory can become unsafe within seconds. A pedestrian may suddenly cross the robot's path, another autonomous vehicle may change direction, or a forklift may emerge from a blind corner. Consequently, robots must continuously update their understanding of the environment and modify their planned actions in real time.

The dynamic obstacle avoidance pipeline typically begins with perception. Sensors such as cameras, LiDARs, radars, depth cameras, ultrasonic sensors, and IMUs provide information about the surrounding environment. Modern robots often combine multiple sensor modalities through sensor fusion to improve robustness. Cameras provide rich semantic information, LiDARs offer accurate geometric measurements, and radars perform well under adverse weather conditions. Together, these sensors create a dynamic representation of the world that includes both static structures and moving entities.

Once objects are detected, the next step is tracking. Object tracking systems estimate the position, velocity, acceleration, and future motion of observed objects. Tracking algorithms such as Kalman Filters, Extended Kalman Filters, Particle Filters, and modern deep-learning-based tracking frameworks help maintain consistent identities for moving objects across time. Tracking is essential because avoidance decisions depend not only on where an object is currently located but also on where it is likely to be in the near future.

Motion prediction extends tracking by estimating future trajectories. Predicting the future behavior of humans and vehicles is inherently uncertain because intelligent agents can change their intentions unexpectedly. Simple prediction models assume constant velocity or constant acceleration, while advanced systems use recurrent neural networks, transformers, graph neural networks, and behavior prediction models. Autonomous driving systems often predict multiple possible future trajectories and assign probabilities to each scenario. This probabilistic approach allows robots to reason under uncertainty and prepare for multiple outcomes.

Dynamic obstacle avoidance is closely related to the concept of collision prediction. Instead of reacting only when an obstacle becomes dangerously close, robots estimate future collisions by analyzing projected trajectories. Concepts such as Time-To-Collision (TTC), Minimum Predicted Distance, and Risk Assessment Metrics are commonly used. By forecasting potential conflicts before they occur, robots gain additional time to plan safer maneuvers.

Reactive obstacle avoidance represents one class of solutions. These methods focus on immediate collision prevention and typically operate at high frequency. Algorithms such as Potential Fields, Dynamic Window Approach (DWA), Vector Field Histogram (VFH), and Follow-the-Gap techniques are widely used in mobile robotics. These approaches evaluate local sensor information and generate control commands that steer the robot away from obstacles while maintaining progress toward a goal. Reactive methods are computationally efficient and highly responsive, making them suitable for real-time systems. However, they may become trapped in local minima or exhibit oscillatory behavior in crowded environments.

To address these limitations, many systems integrate local avoidance with global planning. The global planner generates a long-term route toward the destination, while the local planner continuously adjusts the trajectory to avoid dynamic obstacles. This hierarchical architecture balances long-range optimality with short-term responsiveness. In ROS2 navigation systems, for example, a global planner may use A\* or Hybrid A\*, while a local planner employs DWA, TEB, or Model Predictive Control for dynamic avoidance.

Trajectory optimization provides another powerful framework for dynamic obstacle avoidance. Instead of selecting actions greedily, optimization-based methods compute trajectories that satisfy safety, kinematic, and dynamic constraints. The resulting motion is smoother and more predictable. Techniques such as CHOMP, STOMP, Timed Elastic Band (TEB), and Model Predictive Control optimize robot trajectories while accounting for obstacle motion and uncertainty. These methods are particularly important for autonomous vehicles, industrial robots, and outdoor autonomous platforms operating at higher speeds.

Model Predictive Control has become especially influential because it explicitly considers future system evolution. MPC repeatedly solves an optimization problem over a finite time horizon, predicts future states, evaluates constraints, and selects control actions that minimize a cost function. As new sensor data arrives, the optimization is repeated. This receding-horizon strategy allows robots to adapt continuously to changing environments while preserving stability and safety.

Machine learning has increasingly contributed to dynamic obstacle avoidance. Reinforcement Learning enables robots to learn avoidance policies through trial and error in simulation. Deep neural networks can map sensor observations directly to control commands. More recently, imitation learning and behavior cloning allow robots to learn navigation strategies from expert demonstrations. Foundation models and Vision-Language-Action models may eventually enable robots to reason about complex social navigation scenarios, understanding not only physical motion but also human intentions and contextual cues.

Human-aware navigation introduces additional complexity. Humans are not simple moving obstacles. They follow social conventions, maintain personal space, and expect predictable behavior from robots. A socially aware robot must navigate in ways that feel comfortable and intuitive. This requires modeling human behavior, social norms, group dynamics, and environmental context. In hospitals, airports, shopping malls, and public facilities, human-aware navigation is becoming a critical requirement for widespread robot adoption.

Outdoor autonomous robots face even greater challenges. Environmental uncertainty increases significantly due to weather, uneven terrain, vegetation, construction zones, and unpredictable traffic. Outdoor patrol robots, inspection robots, and autonomous delivery vehicles must handle pedestrians, bicycles, motorcycles, cars, and service vehicles simultaneously. The integration of GNSS, LiDAR, cameras, radar, and high-performance edge AI computing platforms enables robust dynamic avoidance in such demanding conditions.

Multi-robot environments introduce coordination challenges. When multiple robots share the same workspace, avoidance cannot be treated as an isolated problem. Each robot must account for the predicted actions of others. Techniques such as reciprocal collision avoidance, cooperative path planning, distributed optimization, and fleet management systems help coordinate robot motion. These methods are increasingly important in warehouses, logistics centers, smart factories, and autonomous transportation systems.

Safety remains the ultimate objective of dynamic obstacle avoidance. Modern systems often incorporate multiple layers of protection, including emergency braking, safety zones, redundancy mechanisms, and fail-safe behaviors. Functional safety standards and regulatory requirements increasingly influence how avoidance systems are designed and validated. Safety certification demands not only strong performance under normal conditions but also reliable operation under rare and unexpected events.

The future of dynamic obstacle avoidance lies in predictive intelligence and world modeling. Rather than merely reacting to sensor observations, future robots will maintain rich internal models of the environment, predict long-term interactions, understand intentions, and reason about uncertainty. Advances in foundation models, embodied AI, world models, and large-scale robot learning will enable autonomous systems to navigate crowded, dynamic environments with a level of competence approaching that of humans. Dynamic obstacle avoidance will therefore evolve from a low-level navigation function into a comprehensive decision-making capability that connects perception, prediction, planning, control, and intelligent behavior across the entire autonomous robotics stack.

---

# 10_04 동적 장애물 회피 (Dynamic Obstacle Avoidance)

## 한글 버전

동적 장애물 회피는 자율 로봇 분야에서 가장 중요한 핵심 기술 중 하나이다. 실제 환경은 정적인 공간이 아니라 끊임없이 변화하는 공간이기 때문이다. 기존의 경로 계획(Path Planning)이 장애물이 고정되어 있다고 가정하는 반면, 동적 장애물 회피는 이동하는 물체를 지속적으로 인식하고 예측하며 대응해야 한다. 로봇이 창고, 공장, 병원, 공항, 캠퍼스, 도심 또는 실외 산업 현장에서 운영되더라도 사람, 차량, 동물, 다른 로봇과 같은 이동 객체가 지속적으로 위치를 바꾸기 때문에 안전하면서도 효율적인 이동이 요구된다. 따라서 동적 장애물 회피는 실제 환경에서 로봇을 운영하기 위한 필수 기술로 자리 잡고 있다. 이는 Embodied AI and Robotics의 Path Planning 분야에서 핵심 구성 요소로 다루어진다.

동적 장애물 회피가 어려운 이유는 경로 계획을 한 번 계산하는 것으로 문제가 끝나지 않기 때문이다. 정적 환경에서는 충돌이 없는 경로를 계산한 후 목적지까지 그대로 이동할 수 있다. 그러나 동적 환경에서는 장애물의 움직임에 따라 기존 경로가 순식간에 위험해질 수 있다. 보행자가 갑자기 길을 가로지르거나, 다른 자율주행 차량이 차선을 변경하거나, 지게차가 사각지대에서 나타날 수 있다. 따라서 로봇은 주변 환경을 지속적으로 이해하고 실시간으로 행동 계획을 수정해야 한다.

동적 장애물 회피의 첫 단계는 인지(Perception)이다. 카메라, LiDAR, Radar, Depth Camera, 초음파 센서, IMU 등의 센서가 주변 환경 정보를 수집한다. 현대 로봇은 센서 융합을 통해 다양한 센서의 장점을 결합한다. 카메라는 풍부한 의미 정보를 제공하고, LiDAR는 정확한 거리 정보를 제공하며, Radar는 악천후 환경에서도 안정적으로 동작한다. 이러한 센서 데이터는 정적 구조물과 이동 객체를 모두 포함하는 환경 모델을 형성한다.

객체가 탐지되면 다음 단계는 추적(Object Tracking)이다. 추적 시스템은 객체의 위치, 속도, 가속도 및 이동 방향을 추정한다. Kalman Filter, Extended Kalman Filter, Particle Filter와 같은 전통적인 방법부터 딥러닝 기반 추적 기법까지 다양한 기술이 활용된다. 추적은 현재 위치뿐만 아니라 미래 위치를 예측하기 위한 기반 정보를 제공한다.

이후에는 움직임 예측(Motion Prediction)이 수행된다. 사람이나 차량과 같은 지능형 객체는 언제든지 의도를 변경할 수 있기 때문에 미래 행동 예측은 본질적으로 불확실성을 가진다. 가장 단순한 방법은 일정 속도 또는 일정 가속도를 가정하는 것이며, 보다 발전된 시스템은 RNN, Transformer, Graph Neural Network 등을 활용하여 복수의 미래 경로를 예측한다. 자율주행 시스템은 여러 가능한 경로에 확률을 부여함으로써 불확실성을 고려한 의사결정을 수행한다.

동적 장애물 회피는 충돌 예측(Collision Prediction)과 밀접하게 연관된다. 단순히 장애물이 가까워졌을 때 반응하는 것이 아니라 미래의 충돌 가능성을 미리 계산한다. Time-To-Collision(TTC), 최소 예상 거리, 위험도 평가 지표 등이 대표적으로 사용된다. 이를 통해 로봇은 충분한 시간적 여유를 확보하고 더 안전한 회피 동작을 계획할 수 있다.

반응형 장애물 회피(Reactive Obstacle Avoidance)는 가장 널리 사용되는 접근 방식 중 하나이다. Potential Field, Dynamic Window Approach(DWA), Vector Field Histogram(VFH), Follow-the-Gap과 같은 알고리즘은 현재 센서 정보를 기반으로 즉각적인 회피 동작을 생성한다. 계산 비용이 낮고 반응 속도가 빠르기 때문에 실시간 시스템에 적합하지만, 복잡한 환경에서는 지역 최적해에 빠지거나 진동 현상이 발생할 수 있다.

이러한 한계를 해결하기 위해 많은 시스템은 전역 계획(Global Planning)과 지역 계획(Local Planning)을 결합한다. 전역 계획기는 목적지까지의 최적 경로를 생성하고, 지역 계획기는 주변의 동적 장애물에 대응하여 실시간으로 경로를 수정한다. ROS2 Navigation Stack에서는 A\* 또는 Hybrid A\*가 전역 계획을 담당하고, DWA, TEB, MPC가 지역 계획을 담당하는 구조가 일반적이다.

궤적 최적화(Trajectory Optimization)는 더욱 발전된 접근 방식이다. 단순히 즉각적인 행동을 선택하는 것이 아니라 안전성, 동역학 제약, 운동학 제약을 동시에 고려하여 최적의 이동 경로를 계산한다. CHOMP, STOMP, TEB, Model Predictive Control(MPC) 등이 대표적인 기술이다. 이러한 방법은 고속 이동이 필요한 자율주행차나 실외 자율주행 로봇에서 특히 중요하다.

특히 MPC는 미래 상태를 고려하여 최적 제어 문제를 반복적으로 해결한다. 일정 시간 구간에 대해 미래 상태를 예측하고 제약 조건을 평가한 뒤 최적의 제어 입력을 계산한다. 새로운 센서 데이터가 들어오면 계산을 반복함으로써 변화하는 환경에 지속적으로 적응할 수 있다.

최근에는 인공지능과 머신러닝이 동적 장애물 회피에 적극 활용되고 있다. 강화학습은 시뮬레이션 환경에서 반복 학습을 통해 회피 정책을 학습하며, 딥러닝은 센서 입력으로부터 직접 제어 명령을 생성할 수 있다. 또한 모방학습과 행동 복제 기술은 전문가의 주행 데이터를 활용하여 자연스러운 회피 전략을 학습한다. 미래에는 Foundation Model과 Vision-Language-Action 모델이 인간의 의도까지 이해하는 수준의 사회적 내비게이션을 가능하게 할 것으로 기대된다.

사람 중심 내비게이션(Human-Aware Navigation)은 더욱 복잡한 문제를 제기한다. 사람은 단순한 이동 장애물이 아니라 사회적 규칙과 개인 공간을 가진 존재이다. 로봇은 안전할 뿐 아니라 예측 가능하고 편안하게 움직여야 한다. 병원, 공항, 쇼핑몰, 공공시설 등에서는 이러한 사회적 내비게이션 능력이 매우 중요하다.

실외 자율주행 로봇은 더욱 어려운 환경에 직면한다. 날씨 변화, 비포장 지형, 식생, 공사 구간, 차량 흐름 등 다양한 불확실성이 존재한다. 순찰 로봇, 점검 로봇, 배송 로봇은 보행자, 자전거, 오토바이, 자동차를 동시에 고려해야 한다. 이를 위해 GNSS, LiDAR, 카메라, Radar 및 고성능 Edge AI 플랫폼이 활용된다.

다중 로봇 환경에서는 협력 회피(Cooperative Avoidance)가 중요해진다. 여러 대의 로봇이 같은 공간을 공유할 경우 각각의 로봇은 다른 로봇의 미래 행동까지 고려해야 한다. Reciprocal Collision Avoidance, 분산 최적화, 다중 로봇 경로 계획, Fleet Management 기술이 이러한 문제를 해결한다.

동적 장애물 회피의 최종 목표는 안전성이다. 따라서 현대 시스템은 긴급 제동, 안전 구역, 중복 센서, Fail-Safe 동작과 같은 다중 보호 계층을 포함한다. 또한 기능 안전 규격과 인증 요구사항이 시스템 설계에 점점 더 중요한 영향을 미치고 있다.

미래의 동적 장애물 회피는 단순 반응형 시스템을 넘어 예측 기반 지능(Predictive Intelligence)과 월드 모델(World Model)에 기반한 형태로 발전할 것이다. 로봇은 단순히 현재를 인식하는 것이 아니라 환경의 미래 변화를 예측하고, 인간의 의도를 이해하며, 불확실성을 추론하는 능력을 갖추게 될 것이다. Foundation Model, Embodied AI, World Model, 대규모 로봇 학습 기술이 발전함에 따라 동적 장애물 회피는 인지, 예측, 계획, 제어, 의사결정을 통합하는 차세대 자율 로봇 지능의 핵심 기술로 자리매김하게 될 것이다.

##  

## 10.05 Autonomous Navigation

![](images/image7.png){width="7.268055555555556in" height="7.268055555555556in"}

Autonomous Navigation is one of the most fundamental capabilities of intelligent robots and autonomous systems. It refers to the ability of a robot to move from its current location to a desired destination without direct human intervention while safely, efficiently, and reliably interacting with its environment. Autonomous navigation combines perception, localization, mapping, path planning, obstacle avoidance, motion control, and decision-making into a unified system capable of operating in real-world environments. It serves as the central nervous system of mobile robotics and is a cornerstone technology for autonomous vehicles, service robots, industrial AMRs, delivery robots, drones, agricultural machines, and future embodied AI systems. Within the structure of Embodied AI and Robotics, Autonomous Navigation represents the culmination of the entire Path Planning chapter, integrating all previous planning technologies into a complete navigation framework.

The primary objective of autonomous navigation is to enable a robot to understand where it is, determine where it needs to go, and decide how to reach its destination while adapting to dynamic environmental conditions. This seemingly simple task requires solving multiple interconnected problems simultaneously. The robot must perceive its surroundings, estimate its position, construct a representation of the environment, generate feasible routes, avoid obstacles, control its motion, and continuously monitor changes in the environment. Each of these functions must operate in real time and under uncertainty.

At the foundation of autonomous navigation lies perception. Robots rely on sensors to gather information about the surrounding world. Cameras provide visual information, LiDAR sensors generate three-dimensional geometric measurements, radar systems detect objects under adverse weather conditions, ultrasonic sensors measure nearby obstacles, and IMUs provide motion-related data. Modern navigation systems combine these sensor inputs through sensor fusion techniques to improve robustness and reliability. Sensor fusion enables the robot to compensate for the weaknesses of individual sensors and build a more complete understanding of the environment.

Localization is the next essential component. Before a robot can navigate, it must determine its own position within the environment. Localization answers the question, "Where am I?" This problem is surprisingly challenging because sensor measurements are noisy and environmental conditions constantly change. Various localization techniques have been developed, including odometry-based estimation, GPS and GNSS positioning, LiDAR localization, visual localization, and multi-sensor fusion approaches. Advanced systems often employ probabilistic methods such as Kalman Filters, Particle Filters, and Bayesian estimation to achieve robust localization under uncertainty.

Closely related to localization is mapping. A robot operating in an unknown environment must construct a map while simultaneously estimating its position. This challenge is known as Simultaneous Localization and Mapping, or SLAM. SLAM has become one of the most influential technologies in robotics because it enables autonomous operation in environments where prior maps are unavailable. Visual SLAM, LiDAR SLAM, and multi-sensor SLAM systems generate geometric and semantic representations of the environment. These maps provide the spatial knowledge required for navigation, obstacle avoidance, and long-term planning.

Once localization and mapping are established, navigation systems must determine a route to the target destination. This process begins with global path planning. Global planners operate on large-scale maps and seek optimal routes according to specified objectives. These objectives may include minimizing travel distance, minimizing energy consumption, maximizing safety, or avoiding restricted areas. Classical algorithms such as Dijkstra's algorithm and A\* remain widely used because of their efficiency and reliability. More advanced methods, including Hybrid A\*, graph-based planners, and sampling-based planners, can address complex robotic systems with non-holonomic constraints.

However, global planning alone is insufficient in real-world environments. The world is dynamic and unpredictable. Pedestrians, vehicles, animals, and other robots continuously alter the navigational landscape. Therefore, local planning and dynamic obstacle avoidance play critical roles. Local planners adjust trajectories in real time based on current sensor observations. Algorithms such as Dynamic Window Approach, Timed Elastic Band, Model Predictive Control, and reactive obstacle avoidance methods allow robots to adapt safely to changing conditions while maintaining progress toward their goals.

Motion control transforms planned trajectories into physical actions. The navigation system generates velocity commands, steering angles, wheel motions, or actuator signals that move the robot through the environment. Motion control must consider vehicle dynamics, actuator limitations, terrain conditions, and safety constraints. Control methods range from classical PID controllers to advanced Model Predictive Controllers and learning-based control systems. Effective control ensures that planned trajectories can be executed accurately and smoothly.

Autonomous navigation is fundamentally a closed-loop process. The robot continuously perceives the environment, updates its internal state estimate, replans when necessary, and executes corrective actions. This perception-action cycle enables robust behavior even when unexpected events occur. If an obstacle suddenly appears, localization drifts, or environmental conditions change, the navigation system can adapt without requiring human intervention. This closed-loop architecture distinguishes autonomous navigation from simple waypoint following or scripted motion execution.

Modern autonomous navigation increasingly incorporates semantic understanding. Traditional navigation systems focus primarily on geometry and occupancy information. However, future robots must understand the meaning of objects and locations. A robot should recognize doors, hallways, intersections, loading zones, workstations, pedestrians, and traffic signals. Semantic navigation combines perception, computer vision, and artificial intelligence to enable higher-level reasoning. Rather than merely avoiding obstacles, robots can make context-aware decisions based on environmental meaning and operational objectives.

Human-aware navigation has emerged as another important research direction. Robots operating in human environments must respect social conventions and maintain comfortable interactions. Humans expect robots to move predictably, maintain personal space, yield appropriately, and avoid creating discomfort. Social navigation algorithms model human behavior and social norms, allowing robots to coexist naturally with people in hospitals, airports, shopping malls, offices, and public spaces.

Autonomous navigation in outdoor environments introduces additional challenges. Outdoor robots must contend with changing weather, varying terrain, lighting variations, vegetation, construction zones, and GPS-denied areas. Unlike structured indoor environments, outdoor settings contain greater uncertainty and larger operational spaces. Outdoor autonomous robots often combine GNSS, RTK positioning, LiDAR, cameras, radar, and inertial sensors to achieve robust navigation. High-performance edge computing platforms process these sensor streams in real time to support safe and reliable operation.

Autonomous vehicles represent one of the most advanced applications of autonomous navigation. Self-driving cars integrate perception, localization, prediction, planning, and control into a unified architecture capable of operating at high speeds in complex traffic environments. The lessons learned from autonomous driving have influenced many other robotic domains, including warehouse automation, logistics robots, agricultural machines, and autonomous inspection systems.

Recent advances in artificial intelligence are transforming autonomous navigation. Deep learning models improve perception, object recognition, and scene understanding. Reinforcement learning enables robots to learn navigation strategies through experience. World models allow robots to predict future environmental states and evaluate alternative actions before execution. Foundation models and Vision-Language-Action architectures are beginning to bridge the gap between low-level navigation and high-level reasoning. These technologies enable robots to interpret natural language instructions, understand goals, and navigate based on abstract objectives rather than predefined routes.

The emergence of digital twins and simulation platforms has further accelerated navigation development. Simulation environments such as Isaac Sim, Gazebo, Webots, and CARLA allow developers to test navigation systems under diverse scenarios before real-world deployment. Simulation-based validation reduces development costs, improves safety, and enables large-scale data collection for machine learning applications.

Reliability and safety remain central concerns in autonomous navigation. A navigation system must function correctly not only under normal conditions but also during sensor failures, communication interruptions, environmental disturbances, and unexpected events. Redundant sensing, fail-safe mechanisms, safety monitoring systems, and formal verification techniques are increasingly incorporated into autonomous navigation architectures. Regulatory requirements and functional safety standards further drive the development of dependable systems.

The future of autonomous navigation lies in the convergence of robotics, artificial intelligence, and embodied cognition. Future navigation systems will move beyond geometric path planning toward predictive reasoning, contextual understanding, and adaptive decision-making. Robots will build internal world models, understand human intentions, anticipate environmental changes, and collaborate with other autonomous agents. Navigation will evolve from a movement problem into an intelligence problem. As embodied AI advances toward more general capabilities, autonomous navigation will become a core mechanism through which intelligent machines interact with and understand the physical world.

---

# 10_05 자율 내비게이션 (Autonomous Navigation)

## 한글 버전

자율 내비게이션은 지능형 로봇과 자율 시스템의 가장 핵심적인 기능 중 하나이다. 이는 로봇이 인간의 직접적인 개입 없이 현재 위치에서 목표 위치까지 안전하고 효율적으로 이동할 수 있는 능력을 의미한다. 자율 내비게이션은 인지, 위치 추정, 지도 작성, 경로 계획, 장애물 회피, 운동 제어, 의사결정 기술을 통합하여 하나의 완전한 시스템으로 구현된다. 이는 이동 로봇의 중추 신경계와 같은 역할을 하며 자율주행차, 서비스 로봇, 산업용 AMR, 배송 로봇, 드론, 농업 로봇, 미래의 Embodied AI 시스템을 가능하게 하는 핵심 기술이다. Embodied AI and Robotics 구조에서 Autonomous Navigation은 Path Planning 장의 최종 단계로서 앞서 학습한 모든 계획 기술을 통합하는 주제에 해당한다.

자율 내비게이션의 가장 중요한 목표는 로봇이 자신이 어디에 있는지 파악하고, 어디로 가야 하는지 결정하며, 변화하는 환경 속에서 어떻게 목적지에 도달할지를 스스로 판단하는 것이다. 이러한 과정은 생각보다 매우 복잡하다. 로봇은 주변 환경을 인식하고, 자신의 위치를 추정하며, 지도를 구축하고, 최적의 경로를 생성하고, 장애물을 피하며, 실제 움직임을 제어해야 한다. 또한 이 모든 과정은 불확실성이 존재하는 현실 환경에서 실시간으로 수행되어야 한다.

자율 내비게이션의 출발점은 인지(Perception)이다. 로봇은 카메라, LiDAR, Radar, 초음파 센서, IMU와 같은 다양한 센서를 사용하여 환경 정보를 수집한다. 카메라는 풍부한 시각 정보를 제공하고, LiDAR는 정밀한 3차원 거리 정보를 제공하며, Radar는 비나 안개와 같은 악조건에서도 안정적으로 동작한다. 현대의 내비게이션 시스템은 센서 융합 기술을 활용하여 각 센서의 장점을 결합하고 단점을 보완함으로써 더욱 신뢰성 높은 환경 모델을 구축한다.

인지 이후에는 위치 추정(Localization)이 수행된다. 로봇은 먼저 "나는 지금 어디에 있는가?"라는 질문에 답할 수 있어야 한다. 그러나 센서 오차와 환경 변화로 인해 이는 매우 어려운 문제이다. 위치 추정을 위해 오도메트리, GNSS, RTK, 비전 기반 위치 추정, LiDAR 기반 위치 추정, 다중 센서 융합 기술이 활용된다. Kalman Filter, Particle Filter, Bayesian Estimation과 같은 확률 기반 기법은 불확실성을 고려한 안정적인 위치 추정을 가능하게 한다.

위치 추정과 밀접하게 연결된 기술이 지도 작성(Mapping)이다. 로봇이 처음 방문하는 환경에서는 지도가 존재하지 않을 수 있기 때문에 스스로 지도를 생성해야 한다. 이를 동시에 해결하는 기술이 SLAM이다. Visual SLAM, LiDAR SLAM, Multi-Sensor SLAM은 환경의 기하학적 구조와 의미 정보를 포함한 지도를 생성한다. 이러한 지도는 내비게이션의 기반이 되며 장애물 회피와 장기 경로 계획에도 활용된다.

위치와 지도가 확보되면 목적지까지의 경로를 계산해야 한다. 이를 전역 경로 계획(Global Path Planning)이라 한다. 전역 계획기는 전체 지도를 기반으로 최적 경로를 계산한다. 최단 거리, 최소 에너지 소비, 최대 안전성 등 다양한 목적 함수를 고려할 수 있다. Dijkstra 알고리즘과 A\* 알고리즘은 여전히 널리 사용되며, Hybrid A\*나 샘플링 기반 계획 기법은 차량형 로봇과 같은 복잡한 시스템에 적용된다.

그러나 현실 환경에서는 전역 경로만으로 충분하지 않다. 사람, 차량, 동물, 다른 로봇 등 다양한 동적 장애물이 존재하기 때문이다. 따라서 지역 경로 계획(Local Planning)과 동적 장애물 회피가 필수적이다. DWA, TEB, MPC와 같은 알고리즘은 실시간 센서 정보를 기반으로 경로를 수정하여 안전한 이동을 보장한다.

운동 제어(Motion Control)는 계획된 경로를 실제 움직임으로 변환하는 단계이다. 내비게이션 시스템은 속도 명령, 조향각, 바퀴 회전 명령 등을 생성하여 로봇을 움직인다. 이 과정에서는 차량 동역학, 구동기 한계, 지형 특성, 안전 제약조건을 고려해야 한다. PID 제어기부터 MPC, 학습 기반 제어기까지 다양한 기술이 활용된다.

자율 내비게이션은 본질적으로 폐루프 시스템이다. 로봇은 지속적으로 환경을 인식하고 자신의 상태를 업데이트하며 필요 시 재계획을 수행한다. 이러한 Perception-Action Loop 덕분에 예상치 못한 상황에서도 안정적으로 동작할 수 있다. 새로운 장애물이 나타나거나 위치 추정 오차가 발생하더라도 시스템은 스스로 적응할 수 있다.

최근에는 의미 기반 내비게이션(Semantic Navigation)이 중요한 연구 분야로 떠오르고 있다. 기존 내비게이션은 주로 공간 정보와 장애물 정보에 의존했지만, 미래의 로봇은 환경의 의미까지 이해해야 한다. 로봇은 문, 복도, 교차로, 작업 공간, 보행자, 신호등 등을 인식하고 상황에 맞는 행동을 수행할 수 있어야 한다. 이는 컴퓨터 비전과 인공지능 기술이 결합된 고차원적 내비게이션 형태이다.

인간 중심 내비게이션(Human-Aware Navigation) 역시 중요한 분야이다. 인간과 함께 생활하는 로봇은 단순히 충돌을 피하는 것을 넘어 사회적 규범을 이해해야 한다. 사람의 개인 공간을 존중하고 예측 가능한 방식으로 움직여야 하며, 병원이나 공항과 같은 환경에서는 더욱 자연스러운 상호작용이 요구된다.

실외 자율주행 환경은 실내보다 훨씬 복잡하다. 날씨 변화, 비포장 도로, 식생, 공사 구간, GPS 음영 지역 등 다양한 불확실성이 존재한다. 실외 자율주행 로봇은 GNSS RTK, LiDAR, 카메라, Radar, IMU를 결합하여 안정적인 내비게이션을 수행한다. 또한 고성능 Edge AI 플랫폼을 활용하여 대량의 센서 데이터를 실시간으로 처리한다.

자율주행차는 자율 내비게이션의 가장 발전된 형태 중 하나이다. 자율주행차는 인지, 위치 추정, 예측, 계획, 제어를 통합하여 복잡한 도로 환경에서 고속 주행을 수행한다. 이러한 기술은 물류 로봇, 농업 로봇, 순찰 로봇, 점검 로봇 등 다양한 분야로 확장되고 있다.

최근 인공지능 기술은 자율 내비게이션의 수준을 크게 향상시키고 있다. 딥러닝은 인지와 장면 이해를 강화하고, 강화학습은 경험 기반 내비게이션 전략을 학습하게 한다. 월드 모델은 미래 환경을 예측하며, Foundation Model과 Vision-Language-Action 모델은 자연어 명령을 이해하고 추상적인 목표를 기반으로 이동할 수 있는 새로운 가능성을 제시한다.

또한 디지털 트윈과 시뮬레이션 기술은 자율 내비게이션 개발을 가속화하고 있다. Isaac Sim, Gazebo, Webots, CARLA와 같은 플랫폼은 실제 배포 이전에 다양한 시나리오를 검증할 수 있도록 지원한다. 이를 통해 개발 비용을 줄이고 안전성을 향상시키며 대규모 학습 데이터를 확보할 수 있다.

자율 내비게이션에서 가장 중요한 요소는 안전성과 신뢰성이다. 시스템은 정상 상황뿐 아니라 센서 고장, 통신 장애, 환경 변화와 같은 비정상 상황에서도 안정적으로 동작해야 한다. 이를 위해 중복 센서, Fail-Safe 메커니즘, 안전 모니터링 시스템, 형식 검증 기술이 활용된다.

미래의 자율 내비게이션은 로봇공학, 인공지능, Embodied Cognition의 융합 방향으로 발전할 것이다. 단순한 경로 계산을 넘어 미래를 예측하고, 상황을 이해하며, 인간의 의도를 파악하고, 다른 로봇과 협력하는 지능형 시스템으로 진화할 것이다. 결국 내비게이션은 단순한 이동 문제가 아니라 물리 세계를 이해하고 상호작용하는 지능의 핵심 메커니즘으로 발전하게 될 것이다.
