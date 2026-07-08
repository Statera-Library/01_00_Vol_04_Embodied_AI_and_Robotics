**Volume 04. Embodied AI and Robotics**


# Chapter 17. Autonomous Vehicles

![](images/image1.png){width="7.268055555555556in" height="7.268055555555556in"}

Autonomous Vehicles (AVs) represent one of the most advanced forms of embodied artificial intelligence, integrating perception, localization, planning, control, and safety systems into a unified platform capable of operating in complex real-world environments without continuous human intervention. Unlike traditional vehicles that rely entirely on human drivers, autonomous vehicles continuously sense their surroundings, interpret environmental conditions, predict future events, make driving decisions, and execute vehicle control actions in real time. The Autonomous Vehicles section serves as a comprehensive exploration of the technologies that enable machines to navigate safely and efficiently through dynamic road networks.

The chapter begins with **AV System Architecture**, which introduces the overall structure of autonomous driving systems. Modern autonomous vehicles are organized into multiple layers, including sensing, perception, localization, prediction, planning, control, safety, and cloud connectivity. These subsystems operate together to create a complete driving intelligence stack capable of transforming sensor observations into vehicle actions. Understanding this architecture is essential because it provides the foundation upon which all other autonomous driving capabilities are built.

The next section, **Perception for AVs**, focuses on how vehicles understand their surroundings. Cameras, LiDARs, radars, ultrasonic sensors, GNSS receivers, and inertial measurement units provide complementary information about the environment. Through sensor fusion, autonomous vehicles detect lanes, traffic signs, pedestrians, cyclists, vehicles, obstacles, and road conditions. Modern perception systems increasingly rely on deep learning, transformer architectures, and multimodal foundation models to achieve robust scene understanding under diverse environmental conditions.

**Localization and HD Maps** address one of the most critical challenges in autonomous driving: determining the precise position of a vehicle within the world. While GNSS provides global positioning, centimeter-level accuracy often requires integration with LiDAR localization, visual localization, inertial navigation systems, and high-definition maps. HD maps provide detailed representations of road geometry, lane structures, traffic signals, and other semantic information that supports safe navigation and route planning.

The **Behavior Planning** section explores how autonomous vehicles make high-level driving decisions. The vehicle must determine when to change lanes, merge into traffic, yield to pedestrians, stop at intersections, overtake slower vehicles, or respond to unexpected events. Behavior planning combines environmental understanding, prediction models, traffic rules, and risk assessment to select safe and efficient driving strategies. This layer acts as the decision-making brain of the autonomous driving system.

**Motion Planning and Control** convert behavioral decisions into executable vehicle trajectories. Motion planners generate collision-free paths while considering vehicle dynamics, passenger comfort, road constraints, and traffic regulations. Control systems then translate planned trajectories into steering, acceleration, braking, and stability control commands. These modules ensure that the vehicle follows its intended path accurately while maintaining safety and smooth operation.

The final section, **AV Safety and Regulation**, examines the frameworks required for deploying autonomous vehicles in the real world. Safety is a foundational requirement because autonomous vehicles operate in environments where failures can have severe consequences. This chapter covers redundancy architectures, functional safety standards, fail-operational systems, validation methodologies, cybersecurity requirements, and regulatory frameworks. It also explores international standards and certification processes that govern autonomous vehicle deployment.

Together, these six components form the complete technological stack of autonomous driving. They transform a vehicle from a transportation machine into an intelligent mobile robot capable of perceiving, reasoning, planning, and acting within complex physical environments.

---

# How Autonomous Vehicles Connect to the Entire Embodied AI and Robotics Structure (English)

Within the broader structure of Embodied AI and Robotics, Autonomous Vehicles occupy a unique position because they integrate nearly every major robotics discipline into a single real-world system. Autonomous driving can be viewed as one of the most mature and demanding applications of embodied intelligence, requiring the simultaneous operation of perception, mapping, planning, control, learning, safety, and large-scale deployment technologies.

Autonomous Vehicles are directly connected to **Embodied Intelligence** because driving requires continuous interaction between perception and action. A vehicle must constantly observe the environment, interpret changes, and respond appropriately through steering, braking, and acceleration. This closed-loop interaction reflects the fundamental principles of embodied cognition and sensorimotor intelligence.

The connection to the **Perception-Action Loop** is particularly strong. Every autonomous driving decision begins with sensing and ends with physical action. Sensor data from cameras, LiDARs, radars, and IMUs are processed into environmental representations, which are then used to generate vehicle actions. This continuous feedback cycle is one of the clearest examples of real-time perception-action systems operating in the physical world.

Autonomous Vehicles heavily depend on **Robot Perception**, **Computer Vision**, **Object Detection**, **Object Tracking**, **Segmentation**, and **3D Vision**. Modern autonomous driving systems require accurate recognition of traffic participants, road boundaries, obstacles, traffic signals, and environmental conditions. Advances in deep learning perception directly translate into improved vehicle safety and driving performance.

The relationship with **SLAM and Mapping** is equally important. Localization and HD mapping are essentially specialized forms of large-scale robotic mapping. Many techniques developed for robotic SLAM have been adapted and extended for autonomous driving environments. The vehicle must continuously estimate its position while maintaining a consistent representation of the surrounding world.

Autonomous Vehicles also share a deep connection with **Path Planning** and **Robot Control**. Behavior planning corresponds to high-level planning, while motion planning and control correspond to trajectory generation and execution. Techniques such as A\*, RRT, Model Predictive Control, trajectory optimization, and dynamic obstacle avoidance are commonly applied in both robotics and autonomous driving.

The field further benefits from **Reinforcement Learning**, **World Models**, and **Multi-Agent Robotics**. Reinforcement learning can improve decision-making policies, world models enable predictive reasoning about future traffic situations, and multi-agent frameworks help vehicles coordinate with other autonomous vehicles, pedestrians, and intelligent infrastructure.

Autonomous driving is closely related to **Industrial Robotics** because many logistics and transportation robots use technologies originally developed for autonomous vehicles. Outdoor autonomous delivery robots, mining vehicles, agricultural robots, port logistics vehicles, and autonomous inspection platforms all share common perception, localization, and navigation technologies.

There is also a strong relationship with **Edge AI for Robotics**. Autonomous vehicles require real-time processing on embedded computing platforms such as NVIDIA Jetson, automotive-grade GPUs, AI accelerators, and domain controllers. Edge AI enables perception, planning, and control systems to operate with minimal latency while maintaining high computational performance.

Autonomous Vehicles are among the largest users of **Digital Twins**. Virtual simulation environments enable validation of millions of driving scenarios before real-world deployment. Digital twins support system testing, synthetic data generation, scenario replay, and safety verification, making them essential for modern autonomous vehicle development.

The emergence of **Robot Foundation Models** and **Embodied AGI** is expected to transform autonomous driving in the future. Large-scale multimodal models may allow vehicles to reason about complex traffic situations, understand natural language instructions, and generalize across diverse environments. Autonomous vehicles may eventually evolve from rule-based systems into general-purpose embodied agents capable of operating across a wide range of mobility tasks.

Finally, Autonomous Vehicles serve as one of the most practical pathways toward the broader vision of embodied artificial intelligence. They combine sensing, reasoning, prediction, planning, control, safety, and deployment into a single operational system that interacts continuously with the real world. As a result, autonomous driving acts as a bridge between traditional robotics and future embodied AGI systems.

---

# 17 자율주행차 (한글 버전)

## 자율주행차 개요

자율주행차(Autonomous Vehicles)는 인지, 위치추정, 계획, 제어, 안전 시스템을 하나의 통합 플랫폼으로 결합한 대표적인 Embodied AI 시스템이다. 기존 차량이 인간 운전자에게 모든 판단을 의존했다면, 자율주행차는 주변 환경을 지속적으로 인식하고, 상황을 이해하며, 미래를 예측하고, 주행 결정을 내린 후 실제 차량 제어를 수행한다. 따라서 자율주행차는 단순한 이동 수단이 아니라 복잡한 물리 환경에서 스스로 행동하는 지능형 모바일 로봇으로 볼 수 있다.

**17_00 AV System Architecture**에서는 자율주행 시스템 전체 구조를 다룬다. 센서 계층, 인지 계층, 위치추정 계층, 예측 계층, 계획 계층, 제어 계층, 안전 계층, 클라우드 연동 계층 등이 어떻게 구성되는지를 설명한다. 이는 자율주행 기술 전체를 이해하기 위한 기본 골격이 된다.

**17_01 Perception for AVs**에서는 차량이 주변 환경을 어떻게 이해하는지를 다룬다. 카메라, LiDAR, 레이더, 초음파 센서, GNSS, IMU 등의 다양한 센서가 사용되며, 센서 융합을 통해 차선, 신호등, 보행자, 차량, 장애물, 도로 상태를 인식한다. 최근에는 딥러닝과 멀티모달 AI가 핵심 기술로 활용되고 있다.

**17_02 Localization and HD Maps**에서는 차량의 정확한 위치를 추정하는 기술을 다룬다. GNSS만으로는 충분하지 않기 때문에 LiDAR 기반 위치추정, Visual Localization, INS, HD Map 기술이 결합된다. HD Map은 차선 구조, 신호 체계, 도로 형상 등 다양한 의미 정보를 제공하여 안전한 주행을 지원한다.

**17_03 Behavior Planning**은 자율주행 시스템의 의사결정 계층이다. 차선 변경, 교차로 통과, 보행자 양보, 차량 추월, 합류 구간 대응 등 복잡한 교통 상황에서 어떤 행동을 선택할지를 결정한다. 이는 환경 인식, 예측 모델, 교통 법규, 위험도 평가를 종합적으로 고려하여 수행된다.

**17_04 Motion Planning and Control**에서는 행동 계획 결과를 실제 차량 궤적으로 변환한다. 경로 생성, 궤적 최적화, 충돌 회피, 조향 제어, 가감속 제어가 포함되며, 차량이 안전하고 부드럽게 주행하도록 보장한다.

**17_05 AV Safety and Regulation**에서는 실제 상용화를 위한 안전성과 규제를 다룬다. 기능 안전, 중복 시스템, 사이버 보안, 인증 절차, 검증 방법론, 국제 표준 등이 포함되며, 자율주행 시스템의 신뢰성을 확보하기 위한 핵심 분야이다.

이 여섯 개의 구성 요소는 자율주행차를 단순한 차량이 아니라 스스로 인식하고 판단하며 행동하는 지능형 이동 로봇으로 만드는 핵심 기술 스택을 구성한다.

---

# Embodied AI 전체 구조와의 연결성

자율주행차는 Embodied AI and Robotics 전체 구조에서 거의 모든 핵심 기술을 통합하는 대표적인 응용 분야이다. 실제로 자율주행 시스템은 로보틱스의 대부분의 핵심 기술이 집약된 가장 복잡한 이동형 로봇 플랫폼 중 하나라고 볼 수 있다.

Embodied Intelligence와 직접 연결되는 이유는 차량이 지속적으로 환경을 인식하고 행동을 수행하는 센서-행동 루프를 가지고 있기 때문이다. 이는 Embodied Cognition과 Sensorimotor Intelligence의 대표 사례이다.

Perception-Action Loop와는 본질적으로 동일한 구조를 가진다. 카메라, LiDAR, 레이더를 통해 환경을 인식하고, 이를 기반으로 차량이 조향·가속·제동을 수행한다. 따라서 자율주행은 실시간 인지-행동 루프의 대표 응용 사례이다.

Robot Perception, Computer Vision, Object Detection, Object Tracking, Segmentation, Depth and 3D Vision과의 연관성도 매우 높다. 보행자, 차량, 차선, 신호등, 도로 경계 등을 인식해야 하기 때문에 컴퓨터 비전 기술이 자율주행 성능을 결정하는 핵심 요소가 된다.

SLAM and Mapping은 Localization and HD Maps의 기술적 기반이 된다. 실제로 많은 자율주행 위치추정 기술은 로봇 SLAM 연구에서 발전해 왔다.

Path Planning과 Robot Control은 자율주행 시스템의 핵심 엔진이다. 행동 계획은 고수준 계획과 연결되며, Motion Planning은 로봇의 경로 생성과 동일한 문제를 다룬다. MPC, Trajectory Optimization, Dynamic Obstacle Avoidance 등은 양쪽 분야에서 공통적으로 사용된다.

Reinforcement Learning, World Models, Multi-Agent Robotics와도 밀접한 관련이 있다. 강화학습은 의사결정 정책 최적화에 활용될 수 있으며, World Model은 미래 교통 상황 예측에 사용된다. Multi-Agent Robotics는 다른 차량, 보행자, 스마트 인프라와의 상호작용을 이해하는 데 중요하다.

Industrial Robotics와도 연결된다. 물류 로봇, 광산 차량, 농업 로봇, 항만 자율주행 차량, 실외 점검 로봇 등은 자율주행 기술을 기반으로 발전하고 있다. 특히 귀사가 개발 중인 실외 자율주행 플랫폼 역시 이 장의 기술 스택을 직접 활용하는 사례에 해당한다.

Edge AI for Robotics는 자율주행 구현의 필수 요소이다. Jetson Orin, Jetson Thor, RTX 기반 Edge GPU와 같은 고성능 임베디드 컴퓨팅 플랫폼이 실시간 인지와 제어를 담당한다.

Digital Twins는 자율주행 검증 과정에서 핵심 역할을 수행한다. 수백만 개의 가상 시나리오를 통해 실제 도로 주행 전에 안전성과 성능을 검증할 수 있다.

미래에는 Robot Foundation Models와 Embodied AGI가 자율주행 기술을 더욱 발전시킬 것으로 예상된다. 차량은 단순히 규칙 기반으로 행동하는 수준을 넘어, 상황을 이해하고 추론하며 일반화된 지능을 활용하는 이동형 AI 에이전트로 진화할 가능성이 높다.

결국 자율주행차는 Embodied AI 전체 구조에서 인지, 추론, 계획, 제어, 안전, 학습, 실세계 배치를 모두 통합하는 대표적인 Physical AI 플랫폼이며, 미래 Embodied AGI로 가는 가장 현실적이고 중요한 기술적 경로 중 하나라고 할 수 있다.

##  

## 17.00 AV System Architecture

![](images/image2.png){width="7.268055555555556in" height="7.268055555555556in"}

Autonomous Vehicle (AV) System Architecture refers to the complete organizational framework that enables a vehicle to perceive its environment, understand its current state, make driving decisions, generate safe motion plans, execute control commands, and maintain operational safety under complex real-world conditions. It is the foundational structure upon which all autonomous driving capabilities are built. Just as the human body relies on the coordinated interaction of sensory organs, the nervous system, the brain, and muscles, an autonomous vehicle relies on a hierarchy of sensing, computation, decision-making, communication, and actuation systems that work together continuously in real time.

The primary goal of an AV architecture is to transform raw sensor measurements into safe and intelligent driving actions. This transformation occurs through multiple interconnected layers that process information at increasing levels of abstraction. Data originating from cameras, LiDAR sensors, radars, ultrasonic sensors, GNSS receivers, and inertial measurement units is collected and synchronized. The resulting information is then processed through perception systems, localization modules, prediction engines, planning algorithms, and vehicle controllers before finally being translated into steering, throttle, braking, and stability control commands.

At the lowest layer of the architecture lies the sensing subsystem. Modern autonomous vehicles rely on multiple sensor modalities because no single sensor can provide complete environmental awareness under all operating conditions. Cameras provide rich visual information about road markings, traffic signs, traffic lights, vehicles, pedestrians, cyclists, and environmental context. LiDAR sensors generate highly accurate three-dimensional point clouds that allow precise measurement of object positions and shapes. Radar systems provide robust distance and velocity measurements even under adverse weather conditions such as rain, fog, snow, or dust. Ultrasonic sensors support near-field obstacle detection during parking and low-speed maneuvers. GNSS receivers provide global positioning information, while IMUs measure vehicle motion dynamics including acceleration, rotation, and orientation.

Because each sensor possesses unique strengths and limitations, autonomous vehicles depend heavily on sensor fusion. Sensor fusion combines information from multiple sensing modalities to create a more reliable and comprehensive understanding of the surrounding environment. Through sophisticated fusion algorithms, the vehicle can compensate for missing, noisy, or degraded sensor observations. The resulting environmental model provides the foundation for all higher-level autonomous driving functions.

Above the sensing layer is the perception subsystem. Perception transforms sensor measurements into meaningful representations of the environment. This includes detecting vehicles, pedestrians, cyclists, road boundaries, traffic signs, traffic lights, lane markings, construction zones, and other road users. Modern perception systems utilize deep neural networks, transformer-based architectures, semantic segmentation models, object detection frameworks, and multi-object tracking systems. These technologies allow the vehicle to understand not only what objects exist in the environment but also where they are located, how they are moving, and how they may interact with the vehicle in the future.

Localization represents another critical component of AV system architecture. While perception identifies external objects, localization determines the precise position and orientation of the vehicle itself. Accurate localization is essential because autonomous driving decisions depend on knowing exactly where the vehicle is relative to roads, lanes, intersections, and other infrastructure. Localization systems combine GNSS measurements, IMU data, wheel odometry, LiDAR matching, visual localization techniques, and HD maps to achieve centimeter-level positioning accuracy. The integration of multiple localization methods ensures robust operation even when satellite signals become unavailable or unreliable.

HD mapping serves as an important extension of localization. High-definition maps contain detailed information about road geometry, lane structures, traffic signals, speed limits, road curvature, elevation changes, crosswalks, and numerous semantic features. These maps function as a prior representation of the driving environment and provide contextual information that cannot always be observed directly by onboard sensors. Together, localization and HD maps create a spatial framework that supports navigation and planning.

The prediction subsystem operates above perception and localization. Autonomous vehicles must anticipate future events rather than simply react to current observations. Prediction systems estimate the future trajectories and behaviors of surrounding vehicles, pedestrians, cyclists, and other traffic participants. By forecasting likely future scenarios, the vehicle can identify potential risks and prepare appropriate responses. Modern prediction architectures increasingly utilize machine learning, graph neural networks, behavioral modeling techniques, and world models to improve forecasting accuracy in complex traffic environments.

Behavior planning forms the strategic decision-making layer of the architecture. Based on information received from perception, localization, mapping, and prediction modules, the behavior planner determines what the vehicle should do next. This may include lane changes, overtaking maneuvers, merging operations, yielding to pedestrians, stopping at traffic lights, navigating intersections, or responding to emergency situations. Behavior planning must balance safety, legality, efficiency, comfort, and mission objectives simultaneously. The resulting decisions guide all downstream motion planning activities.

Motion planning converts high-level behavioral decisions into detailed vehicle trajectories. A motion planner generates a collision-free path that satisfies road constraints, vehicle dynamics, traffic regulations, passenger comfort requirements, and safety margins. Modern motion planning systems frequently utilize search-based methods, sampling-based algorithms, optimization-based planners, and model predictive approaches. These methods generate feasible trajectories that can be executed safely by the vehicle control system.

The control subsystem is responsible for transforming planned trajectories into physical vehicle actions. Controllers compute steering angles, throttle commands, braking forces, and stability adjustments required to follow the desired trajectory accurately. Advanced control architectures may include PID controllers, Model Predictive Control systems, adaptive controllers, robust controllers, and learning-based control methods. The control layer operates at high frequencies and must respond rapidly to changing environmental conditions while maintaining stable vehicle behavior.

A modern AV architecture also includes a dedicated safety layer that spans every subsystem. Safety mechanisms monitor sensor health, computational integrity, communication reliability, actuator performance, and system behavior. Redundancy is commonly implemented in sensing, computing, power distribution, communication networks, and control systems to ensure continued operation during component failures. Functional safety frameworks such as ISO 26262 guide the design and validation of safety-critical autonomous vehicle systems. Cybersecurity systems further protect the vehicle from malicious attacks, unauthorized access, and software vulnerabilities.

High-performance computing infrastructure forms the computational backbone of the AV architecture. Autonomous vehicles often employ heterogeneous computing platforms that combine CPUs, GPUs, AI accelerators, domain controllers, and real-time processors. These computing resources execute perception algorithms, deep neural networks, sensor fusion pipelines, localization systems, planning modules, and safety monitors simultaneously. Efficient software architectures are required to manage real-time workloads while maintaining deterministic performance.

Communication systems provide connectivity both within the vehicle and beyond it. Internal vehicle networks such as CAN, Automotive Ethernet, FlexRay, and TSN enable communication between sensors, controllers, and actuators. External communication systems support cloud connectivity, fleet management, over-the-air software updates, remote diagnostics, and vehicle-to-everything communication. These capabilities allow autonomous vehicles to benefit from collective learning and continuous system improvement.

Simulation and digital twin technologies have become increasingly important components of AV system architecture. Virtual environments allow engineers to evaluate autonomous driving systems across millions of driving scenarios that would be difficult or impossible to reproduce in the physical world. Simulation supports perception validation, planning verification, safety testing, system optimization, and regulatory certification. Digital twins further enable continuous monitoring and performance analysis throughout the operational lifecycle of the vehicle.

The future evolution of AV system architecture is expected to move toward increasingly integrated AI-native systems. Traditional modular architectures may gradually incorporate foundation models, multimodal reasoning systems, world models, and end-to-end learning frameworks. These technologies could allow vehicles to perform perception, prediction, planning, and decision-making through unified learning-based architectures. Despite these advances, safety, reliability, explainability, and verification will remain essential requirements.

Within the broader Autonomous Vehicles domain, AV System Architecture serves as the foundational layer that connects Perception for AVs, Localization and HD Maps, Behavior Planning, Motion Planning and Control, and AV Safety and Regulation into a coherent operational framework. Every autonomous driving capability ultimately depends upon the effectiveness of this architecture, making it the most fundamental component of the entire autonomous vehicle technology stack.

---

# 한글 버전

## 17_00 AV System Architecture

자율주행차 시스템 아키텍처(AV System Architecture)는 차량이 주변 환경을 인식하고, 자신의 위치를 파악하며, 주행 의사결정을 수행하고, 안전한 주행 경로를 생성한 뒤, 실제 차량 제어를 수행하고, 동시에 안전성을 유지할 수 있도록 하는 전체 기술 구조를 의미한다. 이는 자율주행 기술의 가장 기본적인 토대이며, 모든 자율주행 기능은 이 아키텍처 위에서 구현된다. 인간이 눈, 귀와 같은 감각기관을 통해 정보를 수집하고, 신경계와 뇌를 통해 판단한 뒤, 근육을 통해 행동을 수행하는 것처럼 자율주행차 역시 센서, 컴퓨팅 시스템, 의사결정 시스템, 통신 시스템, 액추에이터가 계층적으로 연결되어 실시간으로 동작한다.

AV 아키텍처의 핵심 목적은 원시 센서 데이터를 안전하고 지능적인 주행 행동으로 변환하는 것이다. 이를 위해 여러 계층의 시스템이 단계적으로 정보를 처리한다. 카메라, LiDAR, 레이더, 초음파 센서, GNSS, IMU에서 수집된 데이터는 동기화 과정을 거친 후 인지 시스템, 위치추정 시스템, 예측 시스템, 계획 시스템, 제어 시스템으로 전달된다. 최종적으로 차량은 조향, 가속, 제동 명령을 생성하여 실제 주행을 수행한다.

가장 하위 계층에는 센서 시스템이 존재한다. 현대 자율주행차는 단일 센서만으로는 충분한 환경 인식이 불가능하기 때문에 다양한 센서를 동시에 사용한다. 카메라는 도로, 차선, 신호등, 표지판, 보행자, 차량 등의 풍부한 시각 정보를 제공한다. LiDAR는 정밀한 3차원 점군 데이터를 생성하여 물체의 거리와 형상을 측정한다. 레이더는 악천후 환경에서도 안정적으로 거리와 속도를 측정할 수 있다. 초음파 센서는 근거리 장애물 감지에 사용되며, GNSS는 전역 위치 정보를 제공하고 IMU는 차량의 가속도와 자세 변화를 측정한다.

각 센서는 장단점이 다르기 때문에 센서 융합(Sensor Fusion)이 필수적이다. 센서 융합은 여러 센서의 정보를 결합하여 더욱 정확하고 신뢰성 높은 환경 모델을 생성한다. 이를 통해 특정 센서의 오류나 데이터 손실을 보완할 수 있으며, 상위 계층의 의사결정 품질을 향상시킨다.

인지(Perception) 계층은 센서 데이터를 의미 있는 환경 정보로 변환한다. 차량, 보행자, 자전거, 신호등, 표지판, 차선, 도로 경계 등을 탐지하고 추적한다. 최신 인지 시스템은 딥러닝, 트랜스포머, 객체 검출, 세그멘테이션, 다중 객체 추적 기술을 활용하여 주변 환경을 이해한다. 이를 통해 차량은 단순히 물체를 발견하는 것을 넘어 물체의 움직임과 미래 행동까지 예측할 수 있는 기반을 확보한다.

위치추정(Localization)은 차량 자신의 위치와 자세를 계산하는 역할을 수행한다. 정확한 위치 정보가 없으면 어떠한 자율주행 기능도 안전하게 수행될 수 없다. GNSS, IMU, 휠 오도메트리, LiDAR 매칭, Visual Localization, HD Map 매칭 기술을 결합하여 센티미터 수준의 위치 정확도를 달성한다.

HD Map은 위치추정의 중요한 보조 역할을 수행한다. HD Map에는 차선 구조, 도로 형상, 신호등 위치, 제한 속도, 교차로 구조, 횡단보도 등의 상세 정보가 저장되어 있다. 이는 차량이 현재 위치를 더욱 정확하게 파악하고 향후 주행 경로를 계획하는 데 활용된다.

예측(Prediction) 계층은 주변 차량과 보행자의 미래 행동을 예측한다. 자율주행차는 현재 상태만 보는 것이 아니라 미래 상황을 예상해야 한다. 예측 시스템은 주변 객체의 이동 경로를 추정하고 잠재적인 위험 상황을 사전에 탐지한다. 최근에는 머신러닝, 그래프 신경망, 행동 모델링, 월드 모델 기술이 활용되고 있다.

행동 계획(Behavior Planning)은 차량이 무엇을 해야 하는지를 결정하는 전략 계층이다. 차선 변경, 추월, 교차로 통과, 합류, 보행자 양보, 정지선 정차 등의 의사결정을 수행한다. 이 과정에서는 안전성, 교통 법규, 승차감, 효율성, 목적지 도달이라는 여러 요소가 동시에 고려된다.

모션 계획(Motion Planning)은 행동 계획 결과를 실제 주행 궤적으로 변환한다. 충돌을 회피하면서도 차량 동역학 제약과 도로 규칙을 만족하는 경로를 생성한다. A\*, RRT, 최적화 기반 계획기, MPC 기반 접근법 등이 대표적으로 사용된다.

제어(Control) 계층은 계획된 경로를 실제 차량 동작으로 변환한다. 조향각, 가속도, 제동력을 계산하여 차량이 목표 경로를 정확하게 추종하도록 만든다. PID, MPC, 적응 제어, 강인 제어, 학습 기반 제어 기술이 활용된다.

안전 계층은 전체 시스템에 걸쳐 존재한다. 센서 상태, 컴퓨팅 상태, 통신 상태, 액추에이터 상태를 지속적으로 모니터링하며 이상 상황을 감지한다. 또한 센서, 컴퓨팅, 전원, 네트워크, 제어 시스템의 중복성을 확보하여 일부 구성 요소가 고장 나더라도 차량이 안전하게 동작할 수 있도록 설계된다. ISO 26262와 같은 기능 안전 표준은 이러한 시스템 설계의 기준이 된다.

고성능 컴퓨팅 플랫폼은 AV 아키텍처의 핵심 기반이다. CPU, GPU, AI Accelerator, Domain Controller, 실시간 프로세서가 결합된 이기종 컴퓨팅 구조가 일반적으로 사용된다. 이러한 플랫폼은 딥러닝 인식, 센서 융합, 위치추정, 계획, 안전 모니터링을 동시에 수행한다.

통신 시스템 역시 중요한 역할을 한다. 차량 내부에서는 CAN, Automotive Ethernet, TSN 등을 사용하며, 외부와는 클라우드 연결, OTA 업데이트, 플릿 관리, V2X 통신을 수행한다. 이를 통해 차량은 지속적으로 학습하고 성능을 개선할 수 있다.

최근에는 시뮬레이션과 디지털 트윈이 AV 아키텍처의 핵심 요소로 자리 잡고 있다. 수백만 개의 가상 시나리오를 통해 시스템을 검증하고, 실제 도로 환경에서 발생할 수 있는 다양한 상황을 사전에 평가할 수 있다. 이는 안전성 확보와 인증 과정에서 매우 중요한 역할을 수행한다.

미래의 AV 아키텍처는 점차 AI 네이티브 구조로 진화할 것으로 예상된다. 파운데이션 모델, 멀티모달 AI, 월드 모델, End-to-End 학습 기술이 통합되면서 기존의 모듈형 구조는 보다 통합된 지능형 구조로 발전할 가능성이 높다. 그러나 안전성, 신뢰성, 설명 가능성, 검증 가능성은 앞으로도 가장 중요한 요구사항으로 남을 것이다.

자율주행차 전체 구조에서 AV System Architecture는 Perception for AVs, Localization and HD Maps, Behavior Planning, Motion Planning and Control, AV Safety and Regulation을 하나의 통합된 시스템으로 연결하는 가장 기본적인 기반 계층이다. 따라서 AV 시스템 아키텍처는 자율주행 기술 전체를 이해하기 위한 출발점이자 핵심 골격이라고 할 수 있다.

##  

## 17.01 Perception for AVs

![](images/image3.png){width="7.268055555555556in" height="7.268055555555556in"}

Perception for Autonomous Vehicles (AVs) is the discipline that enables a vehicle to observe, understand, and interpret its surrounding environment in real time. It serves as the sensory intelligence layer of an autonomous driving system and acts as the foundation upon which localization, prediction, planning, control, and safety functions depend. Just as human drivers rely on their eyes, ears, and cognitive processes to understand road situations, autonomous vehicles rely on a sophisticated perception stack composed of sensors, sensor fusion algorithms, machine learning models, and environmental understanding systems. Without reliable perception, even the most advanced planning and control systems cannot operate safely because they lack an accurate understanding of the world around them.

The primary objective of an AV perception system is to transform raw sensor measurements into a structured representation of the surrounding environment. This representation includes the detection, classification, localization, tracking, and interpretation of all relevant objects and road elements. The perception system must identify vehicles, pedestrians, cyclists, motorcycles, traffic signs, traffic lights, lane markings, road boundaries, construction zones, debris, animals, and countless other environmental features. It must also estimate their positions, velocities, orientations, trajectories, and potential future behaviors. The resulting environmental model becomes the basis for all downstream autonomous driving decisions.

Modern AV perception systems rely on multiple sensing modalities because no individual sensor can provide complete environmental awareness under all operating conditions. Cameras provide rich visual information containing texture, color, shape, semantic context, and object appearance. High-resolution camera systems are particularly effective for recognizing lane markings, traffic signs, traffic lights, road markings, and other visual features. Camera-based perception increasingly utilizes deep convolutional neural networks, transformer architectures, and multimodal foundation models capable of extracting high-level semantic understanding from visual scenes.

LiDAR sensors provide complementary information by generating highly accurate three-dimensional point clouds. Unlike cameras, LiDAR directly measures distances to surrounding objects, creating precise geometric representations of the environment. This capability allows autonomous vehicles to estimate object dimensions, detect obstacles, reconstruct road geometry, and perform accurate spatial reasoning. LiDAR is particularly valuable for localization, obstacle detection, and free-space estimation. As LiDAR technology advances, higher-resolution sensors and lower-cost architectures continue to improve the scalability of autonomous driving systems.

Radar sensors contribute another critical dimension to perception by measuring object distance, velocity, and relative motion under challenging environmental conditions. Radar performs reliably in rain, fog, snow, dust, and low-light situations where optical sensors may experience degraded performance. Modern imaging radar technologies provide increasingly detailed environmental information, enabling improved object detection and tracking. Radar\'s ability to directly measure relative velocity makes it especially useful for collision avoidance, adaptive cruise control, and highway driving applications.

Ultrasonic sensors support short-range perception tasks, particularly during low-speed maneuvers such as parking, docking, and close-proximity obstacle avoidance. While limited in range compared to cameras, LiDAR, and radar, ultrasonic systems provide highly reliable near-field obstacle detection that enhances overall vehicle safety.

The challenge of combining information from multiple sensor modalities leads to the development of sensor fusion systems. Sensor fusion represents one of the most important components of AV perception architecture. Cameras provide semantic understanding, LiDAR provides geometric precision, radar provides velocity estimation and weather robustness, while GNSS and IMU systems contribute motion and positioning information. By integrating these complementary sources, sensor fusion algorithms create a unified environmental model that is more accurate, robust, and reliable than any individual sensor alone.

Sensor fusion can occur at multiple levels. Early fusion combines raw sensor data before feature extraction. Mid-level fusion combines learned representations from different sensors. Late fusion integrates independently generated object detections and scene interpretations. Each approach presents different trade-offs regarding computational complexity, robustness, latency, and scalability. Advanced autonomous driving systems often employ hybrid fusion architectures that combine multiple fusion strategies simultaneously.

Object detection forms one of the core functions of AV perception. Detection algorithms identify and classify traffic participants and environmental objects. Deep learning-based detectors such as convolutional neural networks, transformer-based detectors, and multimodal architectures have significantly improved detection accuracy over the past decade. These systems must operate reliably under varying illumination conditions, weather environments, traffic densities, and geographical regions.

Object tracking extends perception beyond individual observations. Autonomous vehicles must maintain persistent awareness of surrounding objects over time. Multi-object tracking systems associate detections across sequential sensor frames and estimate object trajectories, velocities, and behavioral states. Tracking enables the vehicle to understand dynamic interactions within the environment and predict future movements of traffic participants.

Semantic segmentation and scene understanding provide higher-level environmental interpretation. Rather than identifying isolated objects, segmentation systems classify every pixel or point within the environment according to semantic categories. Roads, sidewalks, lane markings, vegetation, buildings, vehicles, pedestrians, traffic signs, and free space are identified and labeled. This detailed environmental understanding enables more sophisticated planning and decision-making capabilities.

Three-dimensional perception has become increasingly important in autonomous driving. Point cloud processing, depth estimation, occupancy mapping, and 3D object detection allow vehicles to reason about spatial relationships in complex environments. Three-dimensional perception helps determine object dimensions, roadway structures, obstacle locations, and navigable regions. The integration of 3D scene understanding with semantic reasoning creates a comprehensive representation of the surrounding world.

Perception systems must also address adverse environmental conditions. Rain, snow, fog, dust, glare, shadows, nighttime operation, sensor contamination, and occlusions introduce significant challenges. Robust perception architectures incorporate redundancy, uncertainty estimation, confidence scoring, and fault detection mechanisms to maintain reliable operation under degraded conditions. The ability to operate safely across diverse environmental scenarios remains one of the most demanding requirements in autonomous driving.

Artificial intelligence has fundamentally transformed AV perception. Deep learning models now dominate object detection, segmentation, classification, tracking, and scene understanding tasks. Large-scale datasets such as KITTI, nuScenes, Waymo Open Dataset, Argoverse, and BDD100K have accelerated research progress. Recently, transformer architectures, self-supervised learning, foundation models, and multimodal AI systems have begun reshaping perception pipelines by enabling more generalized environmental understanding.

The emergence of Vision-Language Models and multimodal foundation models may further revolutionize autonomous vehicle perception. These systems have the potential to combine visual observations with semantic reasoning, contextual knowledge, and language-based understanding. Future autonomous vehicles may be capable of interpreting complex traffic situations in ways that more closely resemble human cognitive processes.

Computational efficiency is another major consideration in AV perception. Perception pipelines must process enormous volumes of sensor data in real time while operating within strict latency constraints. High-performance computing platforms consisting of GPUs, AI accelerators, domain controllers, and edge computing architectures are required to execute complex perception algorithms at operational speeds. Optimization techniques such as quantization, pruning, model compression, and hardware acceleration play important roles in enabling real-time performance.

Safety is deeply integrated into perception system design. Perception failures can propagate throughout the autonomous driving stack and potentially lead to unsafe behavior. Therefore, modern perception architectures incorporate redundancy, verification systems, uncertainty estimation, anomaly detection, safety monitors, and validation frameworks. Extensive simulation testing, real-world validation, and safety certification processes are used to ensure perception reliability across millions of operational scenarios.

Within the broader Autonomous Vehicle architecture, Perception for AVs serves as the foundational intelligence layer that connects sensing systems with localization, prediction, planning, and control modules. It transforms raw sensor observations into meaningful environmental understanding, enabling the vehicle to perceive the world, reason about its surroundings, and operate safely within complex dynamic environments. As autonomous driving technology advances toward higher levels of autonomy, perception will remain one of the most critical and rapidly evolving components of the entire AV technology stack.

---

# 17_01 자율주행차 인지 시스템 (Perception for AVs)

## 한글 버전

자율주행차 인지 시스템(Perception for AVs)은 차량이 주변 환경을 실시간으로 관찰하고 이해하며 해석할 수 있도록 하는 기술 분야이다. 이는 자율주행 시스템의 감각 지능 계층에 해당하며 위치추정, 예측, 계획, 제어, 안전 기능의 기반이 된다. 인간 운전자가 눈과 귀를 통해 주변 상황을 인식하고 이를 바탕으로 주행 결정을 내리는 것처럼, 자율주행차는 다양한 센서와 인공지능 알고리즘을 활용하여 주변 환경을 이해한다. 인지 시스템이 정확하게 동작하지 않으면 이후의 모든 자율주행 기능 역시 정상적으로 수행될 수 없다.

인지 시스템의 주요 목표는 원시 센서 데이터를 구조화된 환경 정보로 변환하는 것이다. 이 과정에서 차량은 주변의 차량, 보행자, 자전거, 오토바이, 차선, 신호등, 표지판, 공사 구역, 도로 경계, 장애물 등을 탐지하고 분류한다. 또한 각 객체의 위치, 속도, 방향, 이동 경로, 미래 행동 가능성까지 추정한다. 이렇게 생성된 환경 모델은 자율주행 차량의 모든 의사결정 과정에 활용된다.

현대 자율주행차는 다양한 센서를 동시에 활용한다. 카메라는 색상, 질감, 형태, 문자 정보 등 풍부한 시각 정보를 제공한다. 차선, 표지판, 신호등, 도로 표시와 같은 시각적 요소를 인식하는 데 매우 효과적이다. 최근에는 CNN, Transformer, 멀티모달 AI 기술을 활용하여 영상으로부터 더욱 높은 수준의 의미 정보를 추출하고 있다.

LiDAR는 정밀한 3차원 점군(Point Cloud)을 생성하여 주변 환경의 구조를 측정한다. 카메라와 달리 거리 정보를 직접 측정할 수 있기 때문에 객체의 위치와 크기를 정확하게 계산할 수 있다. LiDAR는 장애물 탐지, 자유 공간 추정, 위치추정, 공간 인식에서 핵심 역할을 수행한다.

레이더는 악천후 환경에서 특히 중요한 센서이다. 비, 안개, 눈, 먼지와 같은 조건에서도 안정적으로 물체의 거리와 속도를 측정할 수 있다. 레이더는 상대 속도를 직접 측정할 수 있기 때문에 충돌 방지와 고속도로 주행에서 매우 중요한 역할을 수행한다.

초음파 센서는 저속 주행과 주차 상황에서 사용된다. 감지 거리는 짧지만 근거리 장애물 인식에서는 매우 높은 신뢰성을 제공한다.

다양한 센서의 정보를 결합하는 기술을 센서 융합(Sensor Fusion)이라고 한다. 카메라는 의미 정보를 제공하고, LiDAR는 기하학적 정보를 제공하며, 레이더는 속도 정보를 제공한다. GNSS와 IMU는 차량의 위치와 운동 상태를 제공한다. 센서 융합은 이러한 정보를 통합하여 단일 센서보다 훨씬 정확하고 신뢰성 높은 환경 모델을 생성한다.

센서 융합은 여러 방식으로 수행될 수 있다. 초기 융합은 원시 데이터를 직접 결합하며, 중간 융합은 특징 벡터를 결합하고, 후기 융합은 독립적으로 생성된 결과를 통합한다. 실제 자율주행 시스템은 여러 융합 방식을 혼합하여 사용하는 경우가 많다.

객체 탐지(Object Detection)는 인지 시스템의 핵심 기능이다. 객체 탐지 모델은 차량, 보행자, 자전거, 표지판 등을 인식하고 분류한다. 최근에는 딥러닝과 트랜스포머 기반 검출기가 높은 성능을 제공하고 있으며 다양한 기상 조건과 환경에서도 안정적으로 동작하도록 발전하고 있다.

객체 추적(Object Tracking)은 시간에 따른 객체의 이동을 추적하는 기능이다. 차량은 단순히 현재 객체의 위치만 알아서는 안 되며, 해당 객체가 앞으로 어떻게 움직일 것인지를 이해해야 한다. 다중 객체 추적 시스템은 연속된 센서 프레임을 연결하여 객체의 이동 경로와 속도를 추정한다.

세그멘테이션(Segmentation)과 장면 이해(Scene Understanding)는 환경에 대한 더욱 높은 수준의 해석을 제공한다. 도로, 보도, 건물, 차선, 차량, 보행자, 식생 등을 픽셀 단위 또는 점군 단위로 분류하여 전체 환경 구조를 이해한다. 이를 통해 차량은 어디가 주행 가능 영역인지, 어떤 영역을 회피해야 하는지를 판단할 수 있다.

3차원 인지는 자율주행에서 점점 더 중요해지고 있다. 점군 처리, 깊이 추정, Occupancy Mapping, 3D 객체 검출 기술은 차량이 복잡한 공간 환경을 이해하는 데 활용된다. 이를 통해 차량은 물체의 실제 크기와 거리, 도로 구조, 주행 가능 공간을 정확히 파악할 수 있다.

인지 시스템은 악천후 환경도 처리해야 한다. 비, 눈, 안개, 강한 햇빛, 야간, 센서 오염, 가려짐(Occlusion) 등의 상황은 인지 성능을 크게 저하시킬 수 있다. 따라서 현대 인지 시스템은 중복성, 신뢰도 추정, 불확실성 분석, 이상 탐지 기능을 포함하여 다양한 환경에서도 안정적으로 동작하도록 설계된다.

인공지능은 자율주행 인지 기술을 혁신적으로 발전시켰다. 대규모 데이터셋과 딥러닝 모델은 객체 탐지, 세그멘테이션, 추적, 장면 이해 성능을 크게 향상시켰다. 최근에는 Transformer, Self-Supervised Learning, Foundation Model, Multimodal AI 기술이 적용되면서 보다 일반화된 환경 이해 능력이 가능해지고 있다.

향후 Vision-Language Model과 멀티모달 파운데이션 모델은 자율주행 인지 시스템의 새로운 발전 방향이 될 것으로 예상된다. 차량은 단순히 물체를 인식하는 수준을 넘어 교통 상황의 의미를 이해하고 인간과 유사한 수준의 상황 해석 능력을 갖추게 될 가능성이 있다.

인지 시스템은 엄청난 양의 데이터를 실시간으로 처리해야 하기 때문에 고성능 컴퓨팅 플랫폼이 필수적이다. GPU, AI Accelerator, Domain Controller, Edge AI 플랫폼이 활용되며, 모델 압축과 하드웨어 최적화 기술이 실시간 성능 확보에 중요한 역할을 수행한다.

안전성 역시 인지 시스템 설계의 핵심 요소이다. 인지 오류는 전체 자율주행 시스템의 오류로 이어질 수 있기 때문에 중복 구조, 이상 탐지, 검증 시스템, 안전 모니터링 체계가 반드시 포함된다. 또한 시뮬레이션, 실제 도로 검증, 안전 인증 과정을 통해 수백만 개 이상의 시나리오에서 성능이 검증된다.

자율주행 시스템 전체 구조에서 Perception for AVs는 센서 계층과 위치추정, 예측, 계획, 제어 계층을 연결하는 핵심 지능 계층이다. 이는 원시 센서 데이터를 의미 있는 환경 정보로 변환하여 차량이 주변 세계를 이해하고 안전하게 행동할 수 있도록 지원한다. 자율주행 기술이 발전할수록 인지 시스템은 더욱 중요한 역할을 수행하게 될 것이며, 자율주행 스택 전체에서 가장 빠르게 발전하는 핵심 기술 영역 중 하나로 남을 것이다.

##  

## 17.02 Localization and HD Maps

![](images/image4.png){width="7.268055555555556in" height="7.268055555555556in"}

Localization and High-Definition (HD) Maps form one of the most critical pillars of autonomous vehicle technology. While perception answers the question, "What is around me?", localization answers the equally important question, "Where am I?". Together, localization and HD mapping provide the spatial awareness necessary for safe and reliable autonomous driving. Without accurate localization, an autonomous vehicle cannot determine its position within the road network, identify which lane it occupies, understand its relationship to nearby infrastructure, or execute safe navigation decisions. Localization and HD maps therefore serve as the geographic foundation upon which prediction, planning, control, and safety systems depend.

Human drivers naturally estimate their position using landmarks, road signs, lane markings, and their understanding of the road network. Autonomous vehicles must achieve a similar capability through a combination of sensors, algorithms, and digital maps. The challenge is significantly more demanding because autonomous systems often require positioning accuracy at the decimeter or centimeter level. A vehicle traveling at highway speeds must know not only which road it occupies but also its exact position within a specific lane. Small localization errors can propagate through the planning and control stack, potentially leading to unsafe behavior.

Global Navigation Satellite Systems (GNSS) provide the initial foundation for vehicle localization. Systems such as the Global Positioning System, Galileo, BeiDou, and GLONASS enable vehicles to estimate their global position on Earth. Modern autonomous vehicles often utilize multi-constellation GNSS receivers capable of tracking signals from multiple satellite networks simultaneously. This improves positioning accuracy, reliability, and availability. However, GNSS alone is insufficient for fully autonomous driving because satellite signals are vulnerable to multipath effects, atmospheric disturbances, urban canyon environments, tunnels, dense vegetation, and intentional interference.

To improve positioning accuracy, many autonomous vehicle systems incorporate Real-Time Kinematic (RTK) and Precise Point Positioning (PPP) technologies. RTK systems utilize correction signals from reference stations to achieve centimeter-level positioning accuracy. PPP techniques employ advanced satellite orbit and clock corrections to enhance localization precision. While these technologies significantly improve global positioning performance, they still cannot guarantee continuous operation under all environmental conditions.

For this reason, autonomous vehicles integrate GNSS with Inertial Navigation Systems (INS). An INS consists primarily of Inertial Measurement Units (IMUs) that measure acceleration and rotational motion across multiple axes. By continuously integrating motion measurements, the vehicle can estimate changes in position, orientation, velocity, and heading even when GNSS signals become temporarily unavailable. The combination of GNSS and INS creates a complementary localization framework in which GNSS provides long-term accuracy while inertial navigation provides short-term continuity.

Wheel odometry provides an additional source of localization information. Wheel encoders measure wheel rotations and estimate vehicle displacement over time. While wheel odometry accumulates errors due to wheel slip, tire wear, and surface conditions, it remains valuable when integrated with other localization sources. Modern localization systems commonly fuse GNSS, IMU, and wheel odometry data through Kalman filters, factor graph optimization frameworks, and probabilistic estimation algorithms.

LiDAR localization has emerged as one of the most accurate localization techniques available for autonomous vehicles. Rather than relying solely on global satellite positioning, LiDAR localization compares real-time point cloud measurements with previously generated high-definition maps. By matching observed environmental structures such as buildings, road boundaries, poles, barriers, and vegetation against mapped features, vehicles can estimate their position with extremely high precision. LiDAR localization is particularly effective in urban environments where rich geometric features are available.

Visual localization represents another important approach. Cameras capture images of the environment and compare visual landmarks with reference maps or previously recorded imagery. Feature matching algorithms identify common structures and estimate vehicle position relative to known locations. Advances in deep learning have significantly improved visual localization robustness, enabling operation across varying weather conditions, illumination changes, and seasonal variations.

Simultaneous Localization and Mapping (SLAM) technologies provide an alternative approach when prior maps are unavailable or incomplete. SLAM systems estimate vehicle position while simultaneously constructing maps of the surrounding environment. Visual SLAM, LiDAR SLAM, Visual-Inertial SLAM, and Multi-Sensor SLAM techniques have become fundamental tools in robotics and autonomous driving research. Although large-scale commercial autonomous vehicles often rely on HD maps, SLAM remains essential for map creation, map updating, and operation in previously unmapped environments.

High-Definition Maps extend localization beyond simple positioning. Unlike traditional navigation maps used in consumer applications, HD maps contain highly detailed geometric and semantic representations of the driving environment. These maps include lane-level road geometry, lane boundaries, lane connectivity, traffic signs, traffic signals, speed limits, road curvature, road gradients, intersections, crosswalks, stop lines, guardrails, barriers, utility poles, and numerous other infrastructure elements. HD maps essentially function as a digital representation of the road environment at centimeter-level precision.

The structure of HD maps is often divided into multiple layers. Geometric layers describe physical road structures and spatial relationships. Semantic layers provide information about traffic regulations, lane types, speed limits, and road rules. Localization layers contain highly distinctive environmental features used for position estimation. Routing layers support navigation and route planning. Together, these layers provide a comprehensive digital model of the driving environment.

One of the major advantages of HD maps is their ability to provide prior knowledge. Sensors can only observe what is currently visible within their field of view. HD maps allow the vehicle to understand road structures beyond immediate sensor visibility. For example, a vehicle may know the existence of an upcoming curve, intersection, merge zone, or speed limit change before these elements become directly observable. This predictive knowledge improves planning performance and enhances overall safety.

Map generation itself represents a complex engineering challenge. Dedicated mapping vehicles equipped with high-precision LiDARs, cameras, GNSS receivers, and inertial systems collect enormous amounts of environmental data. This information is processed to generate highly accurate digital road models. As road networks continuously change due to construction, maintenance, traffic modifications, and environmental factors, HD maps must be updated regularly to maintain accuracy.

Cloud infrastructure plays an increasingly important role in HD map management. Autonomous vehicle fleets continuously collect environmental observations that can be compared against existing maps. Changes detected by vehicles can be uploaded to centralized systems for validation and map updates. This crowd-sourced mapping approach enables large-scale maintenance of HD map databases while reducing operational costs.

Localization uncertainty is a critical consideration in autonomous driving. Every position estimate contains some degree of uncertainty resulting from sensor noise, environmental variability, modeling assumptions, and computational limitations. Modern localization systems explicitly estimate uncertainty and propagate confidence information throughout the autonomous driving stack. Planning and safety systems use this information to adjust vehicle behavior under uncertain conditions.

Machine learning is beginning to transform localization and mapping technologies. Deep neural networks are increasingly used for place recognition, feature extraction, map matching, visual localization, and semantic mapping. Emerging foundation models may eventually enable vehicles to localize and navigate using generalized environmental understanding rather than relying exclusively on handcrafted map representations.

The future of localization and HD maps may involve dynamic semantic world models that continuously evolve through fleet learning. Instead of static maps, future autonomous vehicles may utilize living digital representations of the environment that update in real time. These world models could integrate perception, localization, prediction, and planning into unified spatial intelligence systems capable of supporting highly autonomous driving across diverse environments.

Within the overall Autonomous Vehicle architecture, Localization and HD Maps provide the spatial framework that connects perception with behavior planning and motion planning. Perception identifies objects and environmental conditions, localization determines the vehicle's precise position within the world, and HD maps provide contextual understanding of road infrastructure. Together, they create the spatial intelligence layer that allows autonomous vehicles to understand not only what exists around them but also exactly where they are operating within the broader transportation network.

---

# 17_02 Localization and HD Maps

## 한글 버전

Localization and HD Maps는 자율주행 시스템의 가장 중요한 핵심 기술 중 하나이다. 인지(Perception)가 "주변에 무엇이 있는가?"라는 질문에 답한다면, Localization은 "나는 지금 어디에 있는가?"라는 질문에 답한다. 자율주행 차량은 정확한 위치를 알지 못하면 현재 어떤 도로를 주행하고 있는지, 어떤 차선에 위치해 있는지, 주변 인프라와 어떤 관계를 가지고 있는지 판단할 수 없다. 따라서 Localization과 HD Map은 자율주행의 공간 지능(Spatial Intelligence)을 구성하는 핵심 기반 기술이다.

인간 운전자는 도로 표지판, 건물, 차선, 랜드마크를 이용하여 자신의 위치를 자연스럽게 파악한다. 반면 자율주행 차량은 센서와 알고리즘을 이용하여 이를 수행해야 한다. 특히 자율주행에서는 수 미터 수준이 아니라 수십 센티미터 또는 수 센티미터 수준의 위치 정확도가 요구된다. 고속도로에서 주행하는 차량은 단순히 어느 도로 위에 있는지를 아는 것이 아니라, 어느 차선의 어느 위치에 있는지까지 정확하게 알아야 한다.

GNSS(Global Navigation Satellite System)는 차량 위치추정의 기본적인 출발점이다. GPS, Galileo, BeiDou, GLONASS와 같은 위성항법 시스템을 이용하여 전역 위치를 계산한다. 최신 자율주행 차량은 여러 위성 시스템을 동시에 활용하는 Multi-Constellation GNSS 수신기를 사용한다. 그러나 GNSS는 도시 협곡(Urban Canyon), 터널, 숲, 고층 건물, 전파 간섭 등의 영향을 받기 때문에 단독으로는 자율주행에 필요한 정확도와 신뢰성을 제공하기 어렵다.

이를 개선하기 위해 RTK(Real-Time Kinematic)와 PPP(Precise Point Positioning) 기술이 활용된다. RTK는 기준국의 보정 정보를 사용하여 센티미터급 위치 정확도를 제공한다. PPP는 정밀 궤도 정보와 시계 보정 정보를 이용하여 위치 오차를 최소화한다. 하지만 이러한 기술 역시 모든 환경에서 완벽하게 동작하지는 않는다.

따라서 GNSS는 INS(Inertial Navigation System)와 결합된다. INS는 IMU를 사용하여 차량의 가속도와 회전 운동을 측정한다. GNSS 신호가 일시적으로 차단되더라도 차량은 자신의 이동량을 추정할 수 있다. GNSS는 장기 정확도를 제공하고 INS는 단기 연속성을 제공하기 때문에 두 시스템은 상호 보완적으로 동작한다.

휠 오도메트리 역시 중요한 위치추정 정보원이다. 휠 엔코더를 이용하여 차량 이동 거리를 추정한다. 바퀴 미끄러짐이나 타이어 마모로 인해 오차가 누적될 수 있지만 GNSS 및 IMU와 결합하면 유용한 보조 정보가 된다. 실제 시스템에서는 Kalman Filter, Factor Graph Optimization, 확률 기반 추정 기법을 이용하여 여러 센서 정보를 융합한다.

LiDAR Localization은 현재 가장 높은 정밀도를 제공하는 위치추정 기술 중 하나이다. 차량이 실시간으로 획득한 점군 데이터를 HD Map과 비교하여 위치를 계산한다. 건물, 전신주, 가드레일, 도로 경계와 같은 구조물을 지도와 매칭함으로써 매우 높은 위치 정확도를 달성할 수 있다. 특히 도시 환경에서는 풍부한 구조물 정보 덕분에 매우 효과적이다.

Visual Localization은 카메라를 활용하는 위치추정 방법이다. 차량은 현재 촬영한 영상과 저장된 지도 또는 과거 데이터를 비교하여 자신의 위치를 계산한다. 최근에는 딥러닝 기술의 발전으로 조명 변화, 계절 변화, 기상 변화에 강인한 Visual Localization 기술이 등장하고 있다.

SLAM(Simultaneous Localization and Mapping)은 지도 없이 위치를 추정하는 기술이다. 차량은 이동하면서 동시에 지도를 생성하고 자신의 위치를 계산한다. Visual SLAM, LiDAR SLAM, Visual-Inertial SLAM, Multi-Sensor SLAM 등 다양한 형태가 존재한다. 상용 자율주행 차량은 주로 HD Map을 활용하지만, SLAM은 지도 제작과 지도 갱신에 매우 중요한 역할을 수행한다.

HD Map은 일반 내비게이션 지도와는 전혀 다른 개념이다. 일반 지도는 도로 연결 정보 중심이지만, HD Map은 차선 단위의 상세한 도로 구조를 포함한다. 차선 경계, 차선 연결 관계, 교차로 구조, 신호등 위치, 제한 속도, 정지선, 횡단보도, 도로 곡률, 경사도, 가드레일, 전신주 등 수많은 정보를 센티미터 수준의 정확도로 저장한다.

HD Map은 여러 계층으로 구성된다. 기하학 계층은 도로 구조를 표현하며, 의미 계층은 교통 규칙과 차선 정보를 제공한다. 위치추정 계층은 LiDAR 매칭에 사용되는 특징 정보를 저장한다. 경로 계획 계층은 차량의 경로 탐색을 지원한다. 이러한 계층 구조를 통해 HD Map은 자율주행 차량의 디지털 도로 모델 역할을 수행한다.

HD Map의 가장 큰 장점은 사전 지식(Prior Knowledge)을 제공한다는 점이다. 센서는 현재 보이는 정보만 인식할 수 있지만 HD Map은 시야 밖의 정보까지 제공할 수 있다. 차량은 앞으로 다가올 곡선 구간, 교차로, 제한 속도 변경, 합류 구간 등을 미리 알 수 있으며 이를 바탕으로 보다 안전한 주행 전략을 수립할 수 있다.

HD Map 제작은 매우 복잡한 과정이다. 고정밀 LiDAR, 카메라, RTK GNSS, INS가 탑재된 매핑 차량이 도로 데이터를 수집한다. 이후 방대한 데이터를 처리하여 정밀 지도를 생성한다. 또한 공사, 도로 변경, 신호 체계 변경 등으로 인해 지도는 지속적으로 업데이트되어야 한다.

최근에는 클라우드 기반 지도 관리 기술이 발전하고 있다. 자율주행 차량 플릿은 주행 중 환경 변화를 감지하고 이를 중앙 서버에 전송한다. 이를 통해 지도 갱신이 자동화되고 유지 비용을 줄일 수 있다.

Localization에서는 불확실성(Uncertainty) 관리도 매우 중요하다. 모든 위치 추정에는 오차가 존재하며, 이러한 오차를 정량적으로 계산하고 상위 계층에 전달해야 한다. 계획 및 안전 시스템은 위치 신뢰도를 기반으로 보다 보수적이거나 공격적인 행동 전략을 선택할 수 있다.

인공지능 역시 Localization과 Mapping 기술에 영향을 미치고 있다. 딥러닝은 장소 인식, 특징 추출, 지도 매칭, 의미 지도 생성에 활용되고 있다. 향후 파운데이션 모델과 월드 모델 기술이 발전하면 지도와 위치추정은 보다 일반화된 공간 지능 시스템으로 진화할 가능성이 높다.

미래에는 정적인 HD Map 대신 실시간으로 진화하는 Dynamic Semantic World Model이 등장할 것으로 예상된다. 차량들은 플릿 학습을 통해 지속적으로 환경 정보를 공유하며 살아있는 디지털 지도를 구축하게 될 것이다. 이러한 시스템은 인지, 위치추정, 예측, 계획을 하나의 통합된 공간 지능 플랫폼으로 발전시키는 기반이 될 것이다.

자율주행 전체 아키텍처에서 Localization and HD Maps는 Perception과 Behavior Planning 사이를 연결하는 공간 지능 계층이다. 인지가 주변 환경을 이해하고, Localization이 차량의 위치를 계산하며, HD Map이 도로 구조에 대한 맥락 정보를 제공한다. 이 세 요소가 결합되어 자율주행 차량은 주변에 무엇이 있는지뿐만 아니라, 자신이 정확히 어디에 있는지까지 이해할 수 있게 된다. 이는 안전하고 신뢰성 있는 자율주행을 가능하게 하는 핵심 기반 기술이다.

##  

## 17.03 Behavior Planning

![](images/image5.png){width="7.268055555555556in" height="7.268055555555556in"}

Behavior Planning is the decision-making layer of an autonomous driving system responsible for determining what the vehicle should do in a given traffic situation. While perception answers the question "What is happening around me?" and localization answers "Where am I?", behavior planning answers the question "What should I do next?". It acts as the cognitive layer between environmental understanding and motion execution, transforming situational awareness into driving intentions. Within the autonomous vehicle architecture, behavior planning occupies a critical position because it directly influences safety, efficiency, comfort, legality, and overall driving performance.

Human drivers continuously make behavioral decisions while driving. They decide when to change lanes, yield to pedestrians, stop at traffic lights, merge into traffic, overtake slower vehicles, navigate intersections, respond to emergency situations, and adapt to changing road conditions. Autonomous vehicles must replicate these decision-making capabilities through computational algorithms capable of evaluating complex traffic situations in real time. Behavior planning therefore represents one of the most challenging aspects of autonomous driving because it requires reasoning about uncertainty, social interactions, traffic regulations, risk management, and future consequences simultaneously.

The primary objective of behavior planning is to generate high-level driving intentions. These intentions do not specify exact steering angles or throttle commands. Instead, they define strategic actions such as following a lane, changing lanes, yielding, stopping, overtaking, merging, crossing an intersection, performing a U-turn, or pulling over safely. Motion planning and control systems subsequently convert these behavioral intentions into executable trajectories and control commands.

Behavior planning operates on information received from multiple subsystems. Perception provides information about vehicles, pedestrians, cyclists, road infrastructure, traffic signals, lane boundaries, and environmental conditions. Localization determines the vehicle's precise position within the road network. HD maps provide information about road geometry, traffic regulations, lane connectivity, speed limits, and intersection structures. Prediction systems estimate the future behaviors of surrounding traffic participants. By combining these information sources, behavior planning constructs a comprehensive situational understanding that supports intelligent decision-making.

One of the fundamental challenges in behavior planning is predicting and reasoning about dynamic traffic participants. Roads are shared environments where multiple agents interact continuously. Other drivers may accelerate unexpectedly, pedestrians may cross roads unpredictably, cyclists may change direction suddenly, and traffic conditions may evolve rapidly. Behavior planning must therefore account not only for the current state of the environment but also for multiple possible future scenarios. This requirement makes autonomous driving fundamentally different from navigation in static environments.

Traffic rules play a central role in behavior planning. Autonomous vehicles must comply with speed limits, traffic signals, right-of-way rules, lane restrictions, stop signs, pedestrian crossings, and regional driving regulations. However, real-world driving often involves situations where strict rule-following alone is insufficient. For example, temporary construction zones, emergency vehicles, unusual traffic patterns, and unexpected road conditions may require adaptive reasoning beyond predefined rules. Behavior planners must balance legal compliance with practical safety considerations.

Risk assessment is another critical component of behavior planning. Every driving decision carries a certain level of risk. Changing lanes may improve travel efficiency but increase collision risk. Maintaining a large safety margin may improve safety but reduce traffic flow efficiency. Behavior planning systems continuously evaluate the risks associated with potential actions and select strategies that optimize safety while maintaining acceptable levels of efficiency and comfort. Risk-aware decision-making becomes particularly important in dense urban environments where uncertainty is high and interactions are frequent.

Behavior planning can be viewed as a hierarchical decision-making process. At the highest level, route planning determines the overall path from the current location to the destination. Behavior planning operates at the intermediate level by selecting driving maneuvers appropriate for the current situation. Motion planning operates at the lower level by generating precise trajectories that implement those maneuvers. This hierarchical architecture allows complex autonomous driving tasks to be decomposed into manageable decision-making layers.

Finite State Machines (FSMs) have historically been one of the most widely used approaches for behavior planning. In an FSM-based system, driving behaviors are represented as discrete states such as lane following, lane changing, stopping, merging, overtaking, and intersection crossing. Transition rules determine when the vehicle moves from one state to another. FSMs provide interpretability, predictability, and ease of verification. However, they may become increasingly difficult to manage as traffic scenarios grow more complex.

Behavior Trees offer a more flexible alternative to traditional state machines. Originally developed in robotics and gaming, behavior trees organize decision-making logic hierarchically. They enable modular behavior representation, reusable decision structures, and improved scalability. Many modern autonomous driving systems employ behavior trees to manage increasingly complex driving scenarios while maintaining understandable decision logic.

Rule-based systems remain important because autonomous driving must operate within legal and regulatory frameworks. Engineers often encode traffic laws, safety constraints, and operational policies directly into behavior planners. Rule-based systems provide transparency and predictability, which are essential for safety validation and certification. However, purely rule-based approaches may struggle in highly dynamic or ambiguous environments.

Optimization-based behavior planning methods formulate decision-making as a mathematical optimization problem. Candidate actions are evaluated according to objective functions that consider safety, comfort, efficiency, energy consumption, and mission objectives. Optimization frameworks can systematically balance competing objectives and generate rational decision strategies. However, computational complexity can become a challenge when dealing with large numbers of interacting agents.

Machine learning is increasingly influencing behavior planning research. Supervised learning approaches use large driving datasets to learn behavior patterns from human drivers. Reinforcement learning allows autonomous agents to learn decision-making policies through trial-and-error interactions within simulated environments. Imitation learning enables vehicles to reproduce expert driving behaviors. These approaches have demonstrated promising results, particularly in complex urban environments where handcrafted rules may be insufficient.

The emergence of foundation models and world models is creating new opportunities for behavior planning. Vision-language-action architectures may allow autonomous vehicles to reason about traffic situations using generalized knowledge acquired from large-scale training. World models provide predictive representations of future environmental states, enabling more sophisticated planning capabilities. These technologies may eventually support human-like reasoning and contextual understanding in autonomous driving systems.

Interaction-aware planning has become an increasingly important research area. Traditional planning methods often assume that other road users behave independently. In reality, traffic participants continuously influence one another. Drivers communicate intentions through speed adjustments, lane positioning, turn signals, and subtle behavioral cues. Advanced behavior planners attempt to model these interactions and anticipate how surrounding agents may respond to the vehicle's actions.

Comfort considerations also influence behavior planning decisions. Human passengers expect smooth, predictable, and natural driving behavior. Excessive acceleration, abrupt braking, aggressive lane changes, or erratic maneuvers can reduce passenger confidence and acceptance. Therefore, behavior planning systems must balance safety and efficiency with ride quality and passenger comfort.

Ethical considerations occasionally arise in behavior planning discussions. Autonomous vehicles may encounter situations involving conflicting objectives, uncertain outcomes, or unavoidable risks. Although such scenarios are relatively rare, behavior planning frameworks must define principles for handling difficult decisions while maintaining transparency, fairness, and safety.

Validation and verification of behavior planning systems represent major engineering challenges. Unlike low-level control systems, behavior planners must operate in highly diverse and unpredictable environments. Comprehensive testing requires large-scale simulation, scenario generation, real-world driving evaluation, corner-case analysis, and safety assessment. Digital twins and virtual testing environments play increasingly important roles in evaluating behavior planning performance across millions of possible driving scenarios.

Future autonomous driving systems are expected to move toward increasingly intelligent behavior planning architectures. Large-scale AI models, multimodal reasoning systems, fleet learning platforms, and embodied intelligence technologies may enable vehicles to understand traffic situations at a deeper semantic level. Rather than relying solely on predefined rules, future systems may reason about intent, context, social interactions, and long-term consequences in ways that more closely resemble human driving cognition.

Within the overall autonomous vehicle architecture, Behavior Planning serves as the bridge between environmental understanding and vehicle action. Perception identifies the environment, localization determines position, prediction estimates future developments, behavior planning selects strategic driving decisions, motion planning generates executable trajectories, and control systems execute those trajectories. As a result, behavior planning functions as the decision-making brain of the autonomous driving stack, transforming environmental awareness into intelligent driving behavior.

---

# 17_03 Behavior Planning

## 한글 버전

Behavior Planning은 자율주행 시스템에서 차량이 현재 상황에서 무엇을 해야 하는지를 결정하는 의사결정 계층이다. 인지(Perception)가 "주변에서 무엇이 일어나고 있는가?"를 설명하고, 위치추정(Localization)이 "나는 어디에 있는가?"를 알려준다면, Behavior Planning은 "이제 무엇을 해야 하는가?"를 결정한다. 이는 환경 이해와 실제 차량 제어 사이에 위치하는 인지적 의사결정 계층으로서, 자율주행 시스템의 두뇌 역할을 수행한다. 안전성, 효율성, 승차감, 법규 준수, 운행 성능이 모두 이 계층의 결정에 의해 영향을 받는다.

인간 운전자는 운전 중 지속적으로 행동 결정을 수행한다. 차선을 변경할지, 보행자에게 양보할지, 신호등에서 정지할지, 교차로를 통과할지, 느린 차량을 추월할지, 합류 구간에 진입할지 등을 끊임없이 판단한다. 자율주행차 역시 이러한 의사결정을 컴퓨터 알고리즘을 통해 수행해야 한다. 특히 실제 도로 환경에서는 불확실성, 사회적 상호작용, 교통 법규, 위험도, 미래 상황 예측을 동시에 고려해야 하기 때문에 Behavior Planning은 자율주행에서 가장 어려운 문제 중 하나로 평가된다.

Behavior Planning의 주요 목표는 고수준 주행 의도를 생성하는 것이다. 여기서 생성되는 결과는 조향각이나 브레이크 압력과 같은 제어 명령이 아니라, 차선 유지, 차선 변경, 정지, 추월, 합류, 교차로 통과, 유턴, 안전 정차와 같은 전략적 행동이다. 이후 Motion Planning과 Control 계층이 이를 실제 차량 경로와 제어 명령으로 변환한다.

Behavior Planning은 다양한 시스템으로부터 정보를 수신한다. Perception은 주변 차량, 보행자, 자전거, 신호등, 표지판, 도로 구조 정보를 제공한다. Localization은 차량의 정확한 위치를 제공한다. HD Map은 도로 형상, 차선 연결 관계, 제한 속도, 교차로 구조와 같은 정보를 제공한다. Prediction은 주변 객체들의 미래 행동을 예측한다. 이러한 정보가 통합되어 현재 상황에 대한 종합적인 이해가 형성된다.

Behavior Planning의 핵심 과제 중 하나는 동적인 교통 참여자를 고려하는 것이다. 도로는 다수의 에이전트가 동시에 상호작용하는 공간이다. 다른 차량은 갑자기 가속하거나 감속할 수 있고, 보행자는 예기치 않게 도로를 건널 수 있으며, 자전거는 갑작스럽게 방향을 바꿀 수 있다. 따라서 차량은 현재 상태뿐 아니라 여러 미래 가능성을 고려해야 한다.

교통 법규는 Behavior Planning의 중요한 기반이다. 제한 속도, 신호 체계, 양보 규칙, 정지선, 횡단보도, 차선 규제 등을 준수해야 한다. 그러나 실제 환경에서는 공사 구간, 긴급 차량, 비정상적인 교통 상황과 같이 단순한 규칙만으로 해결할 수 없는 문제가 자주 발생한다. 따라서 Behavior Planning은 법규 준수와 현실적인 안전성을 동시에 고려해야 한다.

위험도 평가는 Behavior Planning의 또 다른 핵심 기능이다. 모든 행동에는 위험과 이익이 존재한다. 차선 변경은 효율성을 높일 수 있지만 충돌 위험을 증가시킬 수 있다. 반대로 지나치게 보수적인 행동은 안전성을 높이지만 교통 흐름을 저해할 수 있다. 따라서 시스템은 안전성, 효율성, 승차감 사이에서 균형을 찾아야 한다.

Behavior Planning은 계층적 구조로 이해할 수 있다. 최상위 Route Planning은 목적지까지의 전체 경로를 결정한다. 중간 계층인 Behavior Planning은 현재 상황에 적합한 행동 전략을 선택한다. 하위 계층인 Motion Planning은 실제 주행 궤적을 생성한다. 이러한 구조는 복잡한 자율주행 문제를 효율적으로 분해할 수 있게 한다.

Finite State Machine(FSM)은 가장 오래된 Behavior Planning 기법 중 하나이다. Lane Following, Lane Change, Stop, Merge, Overtake, Intersection Crossing과 같은 상태를 정의하고, 특정 조건에서 상태를 전환한다. FSM은 이해하기 쉽고 검증이 용이하지만, 복잡한 상황이 증가할수록 관리가 어려워질 수 있다.

Behavior Tree는 FSM보다 유연한 구조를 제공한다. 로보틱스와 게임 AI에서 발전한 기술로, 행동을 계층적으로 구성할 수 있다. 재사용성과 확장성이 높기 때문에 최근 자율주행 연구에서 널리 활용되고 있다.

규칙 기반 시스템도 여전히 중요한 역할을 한다. 교통 법규와 안전 정책은 명시적으로 정의될 수 있으며, 이는 검증과 인증 과정에서 큰 장점을 제공한다. 그러나 복잡하고 예외적인 상황에서는 규칙 기반 접근법만으로 충분하지 않을 수 있다.

최적화 기반 Behavior Planning은 행동 선택을 수학적 최적화 문제로 표현한다. 안전성, 승차감, 효율성, 에너지 소비 등을 동시에 고려하여 최적의 행동을 선택한다. 하지만 복잡한 교통 환경에서는 계산 비용이 증가할 수 있다.

머신러닝은 Behavior Planning의 새로운 발전 방향을 제시하고 있다. 지도학습은 인간 운전자 데이터를 학습하여 행동 정책을 생성한다. 강화학습은 시뮬레이션 환경에서 시행착오를 통해 최적 정책을 학습한다. 모방학습은 숙련된 운전자의 행동을 직접 학습한다. 이러한 방법들은 복잡한 도시 환경에서 특히 유망한 결과를 보여주고 있다.

최근 등장한 Foundation Model과 World Model은 Behavior Planning을 더욱 발전시킬 가능성을 보여준다. Vision-Language-Action 모델은 대규모 학습을 통해 일반화된 교통 지식을 습득할 수 있다. World Model은 미래 환경을 예측하여 보다 정교한 의사결정을 가능하게 한다.

상호작용 기반 계획(Interaction-Aware Planning)은 중요한 연구 분야로 부상하고 있다. 실제 도로에서는 모든 차량이 서로 영향을 주고받는다. 운전자들은 속도 조절, 차선 위치, 방향지시등 등을 통해 의도를 표현한다. 차세대 Behavior Planner는 이러한 상호작용을 이해하고 예측하려고 한다.

승차감 역시 중요한 요소이다. 지나친 급가속, 급제동, 공격적인 차선 변경은 승객의 신뢰를 떨어뜨릴 수 있다. 따라서 차량은 안전하고 효율적일 뿐 아니라 인간이 자연스럽다고 느끼는 주행 행동을 수행해야 한다.

Behavior Planning은 자율주행 시스템 검증에서 가장 어려운 영역 중 하나이다. 수많은 교통 상황과 예외 상황을 고려해야 하기 때문이다. 이를 위해 대규모 시뮬레이션, 디지털 트윈, 시나리오 생성, 실제 도로 평가가 활용된다.

미래에는 대규모 AI 모델, 멀티모달 추론 시스템, 플릿 학습, Embodied Intelligence 기술이 Behavior Planning에 통합될 것으로 예상된다. 차량은 단순히 규칙을 따르는 수준을 넘어 교통 상황의 맥락과 의도를 이해하며 인간과 유사한 수준의 판단 능력을 갖추게 될 가능성이 있다.

전체 자율주행 아키텍처에서 Behavior Planning은 환경 이해와 실제 차량 행동을 연결하는 핵심 계층이다. Perception이 환경을 이해하고, Localization이 위치를 계산하며, Prediction이 미래를 예측하면, Behavior Planning은 전략적 결정을 내린다. 이후 Motion Planning이 경로를 생성하고 Control이 이를 실행한다. 따라서 Behavior Planning은 자율주행 시스템 전체에서 실제 의사결정을 담당하는 핵심 두뇌라고 할 수 있다.

##  

## 17.04 Motion Planning and Control

![](images/image6.png){width="7.268055555555556in" height="7.268055555555556in"}

Motion Planning and Control form the core decision-making and execution layers of an autonomous vehicle. While perception systems identify the surrounding environment and localization systems determine the vehicle's position, motion planning and control decide how the vehicle should move safely, efficiently, and comfortably through the world. These functions transform high-level driving intentions into precise steering, acceleration, and braking commands that guide the vehicle along a feasible trajectory. Within the Autonomous Vehicles section of this volume, Motion Planning and Control serves as the bridge between Behavior Planning and Vehicle Actuation, converting strategic driving decisions into physical vehicle motion.

Motion planning can be viewed as the process of determining a future path and trajectory that satisfies multiple objectives simultaneously. An autonomous vehicle must avoid collisions, obey traffic regulations, maintain passenger comfort, minimize travel time, and remain dynamically feasible according to vehicle constraints. Unlike traditional navigation systems that only generate routes on maps, autonomous vehicle motion planners must continuously adapt to changing environments containing moving vehicles, pedestrians, cyclists, construction zones, and unpredictable obstacles.

A hierarchical planning architecture is commonly used in modern autonomous driving systems. At the highest level, route planning determines a global path from an origin to a destination using road network information. Behavior planning then decides driving intentions such as lane keeping, lane changing, merging, yielding, stopping, overtaking, or navigating intersections. Motion planning takes these intentions and generates detailed trajectories that specify future vehicle positions, velocities, accelerations, and orientations over time. Control systems subsequently track these trajectories and convert them into executable commands for the vehicle.

One of the primary challenges in motion planning is balancing safety and efficiency. A planner that behaves too conservatively may create traffic disruptions or fail to complete driving tasks effectively. Conversely, an aggressive planner may increase safety risks. Autonomous driving systems therefore optimize trajectories according to multiple criteria including collision avoidance, smoothness, passenger comfort, traffic compliance, energy efficiency, and robustness against uncertainty.

Path planning and trajectory planning are closely related but distinct concepts. Path planning determines the geometric route through space, while trajectory planning adds temporal information such as velocity and acceleration profiles. A path may define where the vehicle should travel, whereas a trajectory defines both where and when the vehicle should be at each location. Autonomous vehicles require trajectory planning because safe driving depends not only on spatial positioning but also on timing relative to surrounding dynamic agents.

Classical motion planning approaches include graph-based search methods such as Dijkstra's algorithm, A\*, and its variants. These algorithms search through discretized representations of road networks or occupancy grids to identify feasible routes. A\* remains particularly important because it combines optimality with computational efficiency through heuristic guidance. Extensions such as Hybrid A\* incorporate vehicle kinematic constraints and are widely used in autonomous driving applications.

Sampling-based planning methods provide an alternative approach for high-dimensional planning problems. Algorithms such as Rapidly-exploring Random Trees (RRT), RRT\*, and Probabilistic Roadmaps (PRM) explore feasible state spaces by randomly generating candidate states. These techniques are especially useful in complex environments where exhaustive search becomes computationally expensive. RRT\* introduces asymptotic optimality, enabling progressively improved solutions as computation time increases.

Optimization-based planning has become increasingly influential in modern autonomous driving systems. Instead of searching discrete states, optimization methods formulate trajectory generation as a constrained optimization problem. The planner minimizes an objective function while satisfying vehicle dynamics, collision avoidance, road boundaries, and comfort constraints. Techniques such as quadratic programming, nonlinear optimization, spline optimization, and convex optimization are widely employed. These approaches generate smooth trajectories that are particularly suitable for passenger vehicles.

Model Predictive Control has emerged as one of the most important frameworks for integrating planning and control. MPC predicts future vehicle states over a finite horizon using a dynamic vehicle model. At each control cycle, it optimizes future actions while considering constraints and uncertainties. Only the first action is executed before the optimization process repeats. This receding horizon strategy enables adaptive and robust behavior in dynamic environments. MPC naturally incorporates obstacle avoidance, lane keeping, speed regulation, and vehicle stability objectives within a unified framework.

Vehicle control systems ensure that the planned trajectory is accurately followed. Longitudinal control regulates speed through throttle and braking commands, while lateral control governs steering behavior. Together, these controllers maintain trajectory tracking performance under varying road and environmental conditions.

PID control remains one of the most widely used control techniques due to its simplicity and effectiveness. The proportional component responds to current tracking error, the integral component compensates for accumulated error, and the derivative component anticipates future error trends. Although PID controllers are computationally efficient, they may struggle under highly nonlinear driving conditions.

Advanced lateral control techniques include Pure Pursuit, Stanley Control, Linear Quadratic Regulators, and Model Predictive Control. Pure Pursuit determines steering commands by targeting a look-ahead point on the desired path. Stanley Control minimizes cross-track and heading errors and gained prominence through autonomous vehicle competitions. LQR methods optimize control actions based on state-space representations, while MPC explicitly considers future system evolution and constraints.

Vehicle dynamics play a critical role in motion planning and control. Real vehicles cannot instantaneously change direction or speed. Tire forces, suspension characteristics, road friction, vehicle mass distribution, and actuator limitations impose constraints that planners must respect. High-speed autonomous driving requires dynamic models capable of capturing complex vehicle behavior near handling limits.

Uncertainty management represents another major challenge. Sensor measurements contain noise, object predictions are imperfect, and environmental conditions may change rapidly. Motion planners must account for uncertainty using probabilistic models, risk-aware optimization, and robust control strategies. Safety margins are often incorporated into planning algorithms to compensate for imperfect knowledge of the environment.

Machine learning is increasingly influencing motion planning and control. Deep learning models can predict future trajectories of surrounding agents, estimate driving intentions, and assist decision-making processes. Reinforcement learning has demonstrated the ability to learn driving policies directly from interaction data. However, purely learning-based systems remain difficult to certify for safety-critical applications. Consequently, hybrid architectures that combine classical planning methods with learning-based components are becoming increasingly common.

Simulation environments are essential for validating motion planning and control systems. Large-scale testing within digital twins and virtual driving environments enables evaluation across millions of scenarios before real-world deployment. Scenario-based validation focuses on rare and dangerous situations that may be difficult to encounter during physical testing.

Motion Planning and Control ultimately represent the intelligence that transforms perception and decision-making into physical action. They enable autonomous vehicles to navigate complex environments while balancing safety, efficiency, comfort, legality, and robustness. As autonomous driving technology continues to evolve, future planning and control systems will increasingly integrate predictive world models, large-scale learning systems, cooperative vehicle-to-vehicle coordination, and foundation models capable of reasoning about complex traffic situations. These developments will move autonomous vehicles closer to human-level driving competence while maintaining the reliability and consistency required for large-scale deployment.

---

# 17_04 모션 계획 및 제어 (Motion Planning and Control)

## 한글 번역

모션 계획(Motion Planning)과 제어(Control)는 자율주행 차량의 핵심 의사결정 및 실행 계층을 구성한다. 인지 시스템이 주변 환경을 이해하고 위치추정 시스템이 차량의 현재 위치를 파악한다면, 모션 계획과 제어는 차량이 실제로 어떻게 움직여야 하는지를 결정한다. 이 기능들은 상위 수준의 주행 의도를 조향, 가속, 제동과 같은 구체적인 제어 명령으로 변환하여 차량을 목표 경로로 이동시킨다. 자율주행 시스템 구조에서 모션 계획 및 제어는 행동 계획(Behavior Planning)과 차량 구동 계층 사이를 연결하는 핵심 역할을 수행한다.

모션 계획은 미래의 경로와 궤적을 생성하는 과정으로 볼 수 있다. 자율주행 차량은 충돌을 피해야 하며, 교통 법규를 준수해야 하고, 승차감을 유지해야 하며, 이동 시간을 최소화해야 하고, 차량 동역학 제약조건도 만족해야 한다. 일반적인 내비게이션 시스템이 단순히 목적지까지의 경로를 생성하는 것과 달리, 자율주행 차량의 모션 플래너는 주변 차량, 보행자, 자전거, 공사구간 및 예측하기 어려운 장애물을 고려하면서 지속적으로 계획을 수정해야 한다.

현대 자율주행 시스템은 일반적으로 계층형 계획 구조를 사용한다. 최상위 계층인 경로 계획(Route Planning)은 도로 네트워크를 이용하여 출발지에서 목적지까지의 전체 경로를 생성한다. 행동 계획은 차선 유지, 차선 변경, 합류, 양보, 정지, 추월, 교차로 통과와 같은 주행 의도를 결정한다. 모션 계획은 이러한 의도를 실제 차량의 미래 위치, 속도, 가속도, 자세를 포함하는 상세 궤적으로 변환한다. 이후 제어 시스템은 해당 궤적을 추종하면서 실제 조향 및 구동 명령을 생성한다.

모션 계획의 가장 중요한 과제 중 하나는 안전성과 효율성의 균형이다. 지나치게 보수적인 계획기는 교통 흐름을 방해할 수 있으며, 반대로 공격적인 계획기는 안전 위험을 증가시킬 수 있다. 따라서 자율주행 시스템은 충돌 회피, 경로 부드러움, 승차감, 교통 규칙 준수, 에너지 효율성, 불확실성 대응 능력 등을 동시에 고려하여 최적의 궤적을 생성한다.

경로 계획(Path Planning)과 궤적 계획(Trajectory Planning)은 밀접하지만 서로 다른 개념이다. 경로 계획은 공간상에서 어디로 이동할 것인지를 결정하는 반면, 궤적 계획은 여기에 시간 정보를 추가하여 언제 어느 위치에 도달해야 하는지를 정의한다. 안전한 자율주행을 위해서는 단순한 위치 정보뿐 아니라 주변 이동 객체와의 상대적인 시간 관계도 고려해야 하므로 궤적 계획이 필수적이다.

전통적인 모션 계획 기법으로는 Dijkstra, A\* 알고리즘과 같은 그래프 탐색 기반 방법이 있다. 이러한 방법은 도로망이나 점유 격자를 탐색하여 최적 경로를 찾는다. 특히 A\* 알고리즘은 휴리스틱 정보를 활용하여 계산 효율성과 최적성을 동시에 확보하기 때문에 자율주행 분야에서 널리 사용된다. Hybrid A\*와 같은 확장 기법은 차량의 운동학적 제약까지 고려할 수 있어 실제 차량 적용에 적합하다.

샘플링 기반 계획 기법도 널리 활용된다. RRT, RRT\*, PRM과 같은 알고리즘은 상태 공간을 무작위로 탐색하여 가능한 경로를 생성한다. 이러한 방법은 고차원 문제에서 계산 복잡도를 줄일 수 있으며, 복잡한 환경에서도 유연하게 적용할 수 있다. 특히 RRT\*는 시간이 증가할수록 더 우수한 해를 찾을 수 있는 최적성 특성을 가진다.

최근에는 최적화 기반 계획 기법이 매우 중요해지고 있다. 이 접근법은 궤적 생성을 제약조건이 포함된 최적화 문제로 정의한다. 차량 동역학, 충돌 회피, 도로 경계, 승차감 제약을 만족하면서 비용 함수를 최소화하는 궤적을 계산한다. 이차계획법, 비선형 최적화, 스플라인 최적화, 볼록 최적화 등이 대표적으로 사용된다. 이러한 기법은 승용차 수준의 부드러운 주행 궤적을 생성하는 데 매우 효과적이다.

모델 예측 제어(Model Predictive Control, MPC)는 계획과 제어를 통합하는 대표적인 프레임워크로 자리 잡았다. MPC는 차량 모델을 이용해 미래 상태를 예측하고 일정 시간 구간 동안 최적의 제어 입력을 계산한다. 계산된 입력 중 첫 번째 명령만 실행한 후 다시 최적화를 수행하는 반복 구조를 사용한다. 이를 통해 동적인 환경 변화에 유연하게 대응할 수 있으며 차선 유지, 속도 제어, 충돌 회피, 차량 안정성을 하나의 프레임워크 안에서 동시에 다룰 수 있다.

차량 제어 시스템은 계획된 궤적을 정확히 추종하도록 한다. 종방향 제어는 가속 및 제동을 담당하며, 횡방향 제어는 조향을 담당한다. 이 두 시스템이 결합되어 차량은 목표 궤적을 안정적으로 따라가게 된다.

PID 제어는 가장 널리 사용되는 제어 기법 중 하나이다. 비례항은 현재 오차에 반응하고, 적분항은 누적 오차를 보상하며, 미분항은 미래 오차 변화를 예측한다. 계산량이 적고 구현이 간단하지만 강한 비선형성이 존재하는 상황에서는 성능 한계가 존재할 수 있다.

고급 횡방향 제어 기법으로는 Pure Pursuit, Stanley Controller, LQR, MPC 등이 있다. Pure Pursuit는 목표 경로 상의 전방 목표점을 추적하는 방식이며, Stanley Controller는 횡방향 오차와 방향 오차를 동시에 최소화한다. LQR은 상태공간 모델을 기반으로 최적 제어를 수행하며, MPC는 미래 상태와 제약조건을 명시적으로 고려한다.

차량 동역학은 모션 계획과 제어에서 매우 중요한 요소이다. 실제 차량은 즉시 방향이나 속도를 변경할 수 없으며 타이어 힘, 노면 마찰, 서스펜션 특성, 차량 질량 분포, 액추에이터 한계 등의 영향을 받는다. 특히 고속 자율주행에서는 이러한 동역학을 정확히 모델링하는 것이 필수적이다.

불확실성 관리 또한 핵심 과제이다. 센서 데이터에는 노이즈가 존재하고, 주변 객체의 미래 행동 예측은 완벽하지 않으며, 환경은 급격하게 변할 수 있다. 따라서 모션 계획기는 확률 모델, 위험 기반 최적화, 강건 제어 기법을 활용하여 이러한 불확실성을 고려해야 한다.

최근에는 머신러닝과 딥러닝 기술이 모션 계획 및 제어 분야에 적극적으로 도입되고 있다. 딥러닝은 주변 차량의 미래 궤적 예측, 운전자 의도 추정, 행동 예측 등에 활용되고 있으며 강화학습은 주행 정책을 직접 학습할 수 있는 가능성을 보여주고 있다. 다만 안전 인증 문제로 인해 순수 학습 기반 접근보다는 전통적 기법과 학습 기반 기법을 결합한 하이브리드 구조가 주류를 이루고 있다.

시뮬레이션 환경은 모션 계획 및 제어 알고리즘 검증에 필수적이다. 디지털 트윈과 가상 주행 환경을 활용하면 실제 도로에서 경험하기 어려운 수백만 개의 시나리오를 검증할 수 있다. 특히 희귀하지만 위험한 상황을 반복적으로 시험할 수 있다는 점에서 매우 중요하다.

결국 모션 계획 및 제어는 자율주행 차량의 의사결정을 실제 물리적 움직임으로 변환하는 지능의 핵심이다. 이 기술은 차량이 안전성, 효율성, 승차감, 법규 준수, 강건성을 동시에 만족하면서 복잡한 도로 환경을 주행할 수 있도록 만든다. 미래의 자율주행 시스템은 예측형 월드모델, 대규모 학습 시스템, 차량 간 협력 주행, 그리고 교통 상황을 추론할 수 있는 파운데이션 모델과 결합되면서 인간 수준의 주행 능력에 더욱 가까워질 것으로 전망된다.

##  

## 17.05 AV Safety and Regulation

![](images/image7.png){width="7.268055555555556in" height="7.268055555555556in"}

Autonomous Vehicle Safety and Regulation represent the foundation upon which the entire autonomous driving industry is built. While perception, localization, planning, and control enable a vehicle to drive autonomously, safety and regulatory compliance determine whether such systems can be trusted, certified, deployed, and accepted by society. In many respects, safety is not simply another subsystem within autonomous driving; it is the overarching principle that influences the design, development, validation, deployment, operation, and maintenance of every component within an autonomous vehicle. The ultimate objective of autonomous vehicle safety is to ensure that vehicles can operate reliably under both expected and unexpected conditions while minimizing risks to passengers, pedestrians, other road users, property, and the environment.

Safety in autonomous vehicles differs fundamentally from safety in conventional vehicles. Traditional vehicle safety focuses primarily on protecting occupants during accidents through passive safety systems such as seat belts, airbags, crumple zones, and structural reinforcement. Autonomous vehicles must additionally address active safety challenges because the driving system itself becomes responsible for perception, decision-making, and control. Consequently, autonomous vehicle safety extends beyond crash protection and encompasses the entire operational lifecycle of the driving system.

One of the central concepts in autonomous driving safety is Operational Design Domain (ODD). The ODD defines the specific conditions under which an autonomous vehicle is designed to operate safely. These conditions include road types, weather environments, lighting conditions, traffic densities, geographic regions, speed ranges, and infrastructure characteristics. An autonomous vehicle may perform safely within its defined ODD while requiring human intervention or operational restrictions outside those boundaries. Clearly defining and validating the ODD is essential for safe deployment because it establishes the scope of system capabilities and limitations.

The autonomous driving industry frequently classifies vehicle autonomy according to the levels defined by the SAE International. These levels range from Level 0, representing no automation, to Level 5, representing full automation under all driving conditions. As autonomy levels increase, the responsibility for monitoring the environment and responding to driving situations gradually shifts from the human driver to the automated driving system. Higher levels of automation require significantly greater safety assurance because failures can have direct consequences without immediate human intervention.

Functional Safety is one of the most important engineering disciplines within autonomous vehicle development. Functional safety focuses on ensuring that electrical and electronic systems operate correctly even when faults occur. The primary international standard governing automotive functional safety is ISO. This framework provides methodologies for hazard analysis, risk assessment, safety requirement specification, system design, verification, validation, and lifecycle management. Through rigorous engineering processes, ISO 26262 helps manufacturers identify potential hazards and implement mechanisms that prevent faults from causing unsafe behavior.

Hazard Analysis and Risk Assessment (HARA) serves as the starting point for functional safety engineering. Engineers systematically identify potential hazardous events, evaluate their severity, estimate exposure probabilities, and assess controllability. The resulting analysis determines Automotive Safety Integrity Levels (ASILs), which guide the rigor required during system development. Components associated with higher ASIL classifications require stricter design, testing, verification, and validation procedures.

Redundancy plays a critical role in autonomous vehicle safety architecture. Human drivers naturally provide redundancy in traditional vehicles because they can compensate for system failures. In highly autonomous vehicles, the automated system must provide its own redundancy. Sensor redundancy ensures that failures in one sensing modality can be compensated by others. Computational redundancy allows backup processing units to continue operation if primary systems fail. Power redundancy protects against electrical failures, while communication redundancy maintains information flow across vehicle networks. These mechanisms collectively improve system resilience and fault tolerance.

Perception safety represents a particularly challenging area because autonomous vehicles depend heavily on environmental understanding. Cameras may be affected by lighting conditions, LiDARs may experience degradation due to weather, and radar measurements may contain ambiguities. Safety-oriented perception systems incorporate sensor fusion, confidence estimation, anomaly detection, fault diagnosis, and uncertainty modeling to improve reliability. The system must continuously evaluate the quality of perception outputs and respond appropriately when confidence levels decrease.

Safety also extends to localization and mapping systems. Position estimation errors can lead to incorrect lane assignments, navigation mistakes, and unsafe maneuvers. Therefore, localization systems employ integrity monitoring, redundancy mechanisms, consistency checks, and confidence estimation frameworks. The vehicle must understand not only its estimated position but also the uncertainty associated with that estimate.

Planning and control safety focus on ensuring that generated trajectories remain safe under all foreseeable conditions. Motion planners incorporate collision avoidance constraints, vehicle dynamics limitations, traffic regulations, and emergency response strategies. Control systems continuously monitor actuator performance and vehicle stability. If unsafe conditions are detected, fallback strategies allow the vehicle to transition into a minimal-risk condition, such as safely stopping on the roadside or reducing speed until safe operation can be restored.

Safety Of The Intended Functionality (SOTIF) addresses hazards that may arise even when no hardware or software faults are present. The international standard ISO focuses on limitations of sensing, perception, prediction, and decision-making systems operating in complex environments. For example, unusual lighting conditions, rare object appearances, or unexpected traffic situations may challenge perception systems despite the absence of technical failures. SOTIF provides methodologies for identifying and mitigating such performance-related risks.

Cybersecurity has become an increasingly important aspect of autonomous vehicle safety. Modern vehicles contain hundreds of electronic control units, complex communication networks, cloud connectivity systems, and software-defined architectures. These technologies introduce potential attack surfaces that malicious actors may exploit. Automotive cybersecurity standards such as UNECE and ISO establish frameworks for threat analysis, risk management, secure software development, vulnerability monitoring, and incident response. Cybersecurity is now considered an integral component of overall vehicle safety.

Validation and verification represent some of the most demanding activities in autonomous vehicle development. Traditional automotive testing methods are insufficient because autonomous vehicles must handle an enormous variety of environmental conditions and edge cases. Engineers employ simulation environments, digital twins, closed-course testing, scenario-based evaluation, software-in-the-loop testing, hardware-in-the-loop testing, and real-world driving trials. Millions of virtual scenarios may be executed to evaluate system behavior under rare and hazardous conditions that would be impractical or unsafe to reproduce physically.

Scenario-based testing has emerged as a particularly important methodology. Rather than relying solely on accumulated driving mileage, engineers systematically construct challenging traffic situations involving pedestrians, cyclists, intersections, adverse weather conditions, sensor failures, and unusual road events. These scenarios help identify weaknesses in autonomous driving systems and improve overall safety performance.

Regulatory frameworks for autonomous vehicles continue to evolve worldwide. Governments and regulatory organizations are developing policies that balance innovation with public safety. Different countries and regions often adopt different approaches to autonomous vehicle deployment, certification, liability, insurance, data governance, and operational oversight. International organizations such as United Nations Economic Commission for Europe, National Highway Traffic Safety Administration, and European Union play major roles in shaping regulatory standards and harmonization efforts.

Liability represents a unique challenge in autonomous driving. In traditional vehicles, responsibility generally resides with the human driver. In autonomous systems, responsibility may involve vehicle manufacturers, software developers, fleet operators, infrastructure providers, or vehicle owners. Regulatory frameworks must therefore address complex legal questions regarding accountability, insurance coverage, accident investigation, and fault attribution.

Data governance and privacy have also become important regulatory considerations. Autonomous vehicles continuously collect large volumes of sensor data that may include information about individuals, locations, infrastructure, and driving behaviors. Regulations must balance operational requirements with privacy protections, data ownership rights, cybersecurity requirements, and ethical considerations.

Artificial intelligence introduces additional regulatory challenges because many modern autonomous driving systems rely on machine learning models. Regulators increasingly focus on explainability, transparency, bias mitigation, robustness, fairness, and model validation. Future regulations may require manufacturers to demonstrate not only system performance but also the trustworthiness and accountability of AI decision-making processes.

Fleet safety management is becoming increasingly important as autonomous vehicles transition from individual prototypes to large-scale deployments. Fleet operators must monitor vehicle health, software updates, cybersecurity status, maintenance schedules, operational performance, and safety metrics across thousands of vehicles. Cloud-based fleet management platforms enable continuous monitoring and rapid response to emerging issues.

The future of autonomous vehicle safety is likely to involve increasingly sophisticated safety architectures that combine traditional engineering methods with artificial intelligence. Predictive safety systems may anticipate failures before they occur. Digital twins may continuously evaluate operational risk in real time. Fleet learning systems may enable vehicles to share safety knowledge across entire transportation networks. World models and foundation models may provide deeper situational understanding that improves both safety and operational performance.

Within the overall Autonomous Vehicle architecture, AV Safety and Regulation function as the governing framework that spans every subsystem. Perception, localization, prediction, behavior planning, motion planning, control, computing infrastructure, communication systems, and cloud services must all operate within defined safety requirements and regulatory constraints. Safety therefore acts as the unifying principle that transforms autonomous driving technology from an engineering capability into a deployable and trustworthy transportation system. It is the final layer that enables society to place confidence in autonomous vehicles and ultimately serves as the bridge between technological innovation and real-world adoption.

---

# 17_05 AV Safety and Regulation

## 한글 버전

자율주행차 안전 및 규제(AV Safety and Regulation)는 자율주행 산업 전체를 지탱하는 핵심 기반이다. 인지, 위치추정, 계획, 제어 기술이 차량을 자율적으로 주행하게 만든다면, 안전성과 규제는 그러한 시스템이 신뢰받고 인증받으며 실제 사회에 배치될 수 있도록 만든다. 안전은 단순한 하나의 기술 모듈이 아니라 자율주행 시스템의 설계, 개발, 검증, 운영, 유지보수 전 과정에 영향을 미치는 최상위 원칙이다. 자율주행 안전의 궁극적인 목표는 차량이 예상 가능한 상황뿐 아니라 예상하지 못한 상황에서도 안전하게 동작하여 승객, 보행자, 다른 교통 참여자, 재산, 환경에 대한 위험을 최소화하는 것이다.

기존 차량의 안전은 주로 충돌 발생 시 탑승자를 보호하는 수동 안전(Passive Safety)에 초점이 맞춰져 있었다. 에어백, 안전벨트, 차체 구조 강화 등이 대표적인 예이다. 그러나 자율주행차에서는 차량 자체가 운전 역할을 수행하기 때문에 능동 안전(Active Safety)이 더욱 중요해진다. 따라서 자율주행 안전은 충돌 보호를 넘어 인지, 판단, 제어 과정 전체를 포함하는 개념으로 확장된다.

자율주행 안전의 핵심 개념 중 하나는 ODD(Operational Design Domain)이다. ODD는 차량이 안전하게 동작하도록 설계된 환경 조건의 범위를 정의한다. 여기에는 도로 종류, 기상 조건, 조도 환경, 교통 밀도, 지리적 영역, 속도 범위, 인프라 특성 등이 포함된다. 차량은 ODD 내에서는 안전하게 동작할 수 있지만, 그 범위를 벗어나면 제한된 기능만 수행하거나 인간의 개입이 필요할 수 있다. 따라서 ODD 정의와 검증은 안전한 상용화를 위한 출발점이다.

자율주행 수준은 일반적으로 SAE International가 정의한 Level 0부터 Level 5까지의 단계로 구분된다. 레벨이 높아질수록 환경 감시와 의사결정 책임이 인간 운전자에서 자율주행 시스템으로 이동한다. 따라서 높은 수준의 자율주행일수록 더욱 엄격한 안전 검증이 요구된다.

기능 안전(Functional Safety)은 자율주행 안전의 핵심 분야이다. 이는 전기·전자 시스템에 결함이 발생하더라도 차량이 안전하게 동작하도록 보장하는 기술이다. 대표적인 국제 표준은 ISO이다. 이 표준은 위험 분석, 안전 요구사항 정의, 시스템 설계, 검증, 확인, 운영 전 과정에 대한 체계를 제공한다.

기능 안전의 출발점은 HARA(Hazard Analysis and Risk Assessment)이다. 엔지니어는 잠재적인 위험 상황을 식별하고, 위험의 심각도와 발생 가능성, 운전자의 제어 가능성을 평가한다. 이를 통해 ASIL(Automotive Safety Integrity Level)이 결정되며, 높은 ASIL 등급일수록 더욱 엄격한 개발 및 검증 절차가 요구된다.

중복성(Redundancy)은 자율주행 안전 구조의 핵심 요소이다. 인간 운전자가 없는 상황에서는 시스템 스스로 장애를 견뎌야 한다. 센서 중복성은 하나의 센서가 고장 나더라도 다른 센서가 기능을 보완하도록 한다. 컴퓨팅 중복성은 주 프로세서 장애 시 백업 시스템이 동작하도록 한다. 전원 및 통신 중복성 역시 전체 시스템의 신뢰성을 향상시킨다.

인지 안전성도 매우 중요하다. 카메라는 야간이나 역광에 영향을 받을 수 있고, LiDAR는 악천후에서 성능이 저하될 수 있으며, 레이더는 특정 환경에서 오탐지를 발생시킬 수 있다. 따라서 센서 융합, 신뢰도 추정, 이상 탐지, 불확실성 분석이 필수적으로 적용된다.

위치추정과 지도 시스템도 안전 관점에서 관리되어야 한다. 위치 오차는 잘못된 차선 판단이나 위험한 경로 생성으로 이어질 수 있다. 따라서 위치추정 시스템은 무결성 모니터링, 신뢰도 평가, 중복 구조를 통해 안정성을 확보한다.

계획 및 제어 계층 역시 안전 요구사항을 만족해야 한다. 생성된 경로는 충돌 회피, 차량 동역학 한계, 교통 법규를 모두 만족해야 한다. 또한 위험 상황이 발생하면 차량은 최소 위험 상태(Minimal Risk Condition)로 전환할 수 있어야 한다. 예를 들어 도로 가장자리로 안전하게 정차하거나 속도를 줄이는 방식이 이에 해당한다.

SOTIF(Safety Of The Intended Functionality)는 고장이 없는 상황에서도 발생할 수 있는 위험을 다룬다. 대표 표준은 ISO이다. 예를 들어 특이한 조명 환경이나 매우 드문 객체 형태로 인해 인지 시스템이 오판할 수 있다. SOTIF는 이러한 성능 한계에서 발생하는 위험을 분석하고 완화하는 방법론을 제공한다.

사이버 보안은 최근 자율주행 안전에서 매우 중요한 요소가 되었다. 현대 차량은 수백 개의 ECU와 네트워크, 클라우드 연결 기능을 포함한다. 이에 따라 해킹과 악성 공격 위험이 증가하였다. UNECE 및 ISO와 같은 표준은 위협 분석, 위험 관리, 보안 소프트웨어 개발, 취약점 관리 체계를 제공한다.

검증과 확인(Validation and Verification)은 자율주행 개발에서 가장 큰 과제 중 하나이다. 실제 도로 주행만으로는 모든 상황을 검증할 수 없기 때문에 시뮬레이션, 디지털 트윈, Software-in-the-Loop, Hardware-in-the-Loop, 폐쇄 시험장 시험, 실제 도로 시험이 함께 활용된다. 수백만 개의 가상 시나리오가 실행되어 시스템 안전성을 평가한다.

시나리오 기반 검증은 특히 중요하다. 보행자 돌발 진입, 악천후, 센서 고장, 복잡한 교차로, 공사 구간과 같은 다양한 상황을 인위적으로 생성하여 시스템의 대응 능력을 평가한다.

규제 체계는 국가마다 다르게 발전하고 있다. 자율주행 차량의 인증, 보험, 책임 소재, 데이터 관리, 운영 기준을 정의하기 위해 다양한 정부 기관과 국제기구가 협력하고 있다. United Nations Economic Commission for Europe, National Highway Traffic Safety Administration, European Union 등이 주요 역할을 수행한다.

책임(Liability)은 자율주행 시대의 새로운 문제이다. 사고 발생 시 책임이 운전자에게 있는지, 제조사에게 있는지, 소프트웨어 개발사에게 있는지, 차량 운영사에게 있는지 판단해야 한다. 따라서 보험과 법률 체계 역시 새로운 형태로 발전하고 있다.

데이터 거버넌스와 개인정보 보호도 중요한 규제 대상이다. 자율주행차는 주변 환경에 대한 방대한 데이터를 수집하기 때문에 데이터 소유권, 개인정보 보호, 보안 관리 체계가 필요하다.

AI 기반 자율주행 시스템이 증가하면서 설명 가능성, 투명성, 공정성, 강건성에 대한 요구도 높아지고 있다. 향후 규제는 단순히 성능만이 아니라 AI 의사결정 과정의 신뢰성까지 검증하는 방향으로 발전할 가능성이 높다.

플릿 운영 안전성도 중요해지고 있다. 수천 대의 자율주행차가 동시에 운영될 경우 차량 상태, 소프트웨어 버전, 보안 상태, 유지보수 이력, 운영 성능을 지속적으로 모니터링해야 한다. 클라우드 기반 플릿 관리 시스템은 이러한 요구를 지원한다.

미래의 자율주행 안전은 AI와 전통적인 안전 공학이 결합된 형태로 발전할 것으로 예상된다. 디지털 트윈은 실시간 위험 분석을 수행하고, 플릿 학습은 차량 간 안전 지식을 공유하며, 월드 모델은 더욱 깊은 상황 이해를 제공할 수 있다.

전체 자율주행 아키텍처에서 AV Safety and Regulation은 모든 계층을 아우르는 최상위 프레임워크이다. 인지, 위치추정, 예측, 행동 계획, 경로 계획, 제어, 컴퓨팅, 통신, 클라우드 시스템은 모두 안전성과 규제 요구사항을 만족해야 한다. 결국 안전은 자율주행 기술을 단순한 연구 기술이 아닌 실제 사회에서 신뢰받고 사용될 수 있는 교통 시스템으로 전환시키는 핵심 요소이며, 기술 혁신과 사회적 수용성을 연결하는 마지막 단계라고 할 수 있다.
