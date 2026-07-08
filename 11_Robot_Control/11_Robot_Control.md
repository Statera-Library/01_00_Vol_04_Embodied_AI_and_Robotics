**Volume 04. Embodied AI and Robotics**


# Chapter 11. Robot Control

![](images/image1.png){width="7.268055555555556in" height="7.268055555555556in"}

Robot Control is the discipline that transforms high-level decisions, plans, and intentions into precise physical actions. While perception allows a robot to understand the world and planning determines what the robot should do next, control is responsible for executing those decisions in the real world. It is the bridge between intelligence and physical motion. Without effective control systems, even the most advanced perception and planning algorithms cannot produce reliable robotic behavior.

At its core, robot control concerns the regulation of dynamic systems. Every robot operates within the constraints imposed by physics, including inertia, friction, actuator limitations, external disturbances, and environmental uncertainty. The purpose of control algorithms is to ensure that a robot follows desired trajectories, maintains stability, achieves target positions, regulates forces, and responds appropriately to changing conditions. Control systems continuously compare desired states with actual states and generate corrective actions to minimize errors.

The foundation of robot control begins with classical control theory. Concepts such as feedback loops, stability analysis, transfer functions, frequency response, and state-space representations provide the mathematical framework for understanding robotic behavior. Feedback control is particularly important because it allows robots to compensate for disturbances and uncertainties. By continuously measuring system outputs and adjusting inputs, feedback control enables robust and adaptive operation in dynamic environments. These principles form the basis of nearly all modern robotic control architectures.

One of the most widely used control methods is PID Control. Proportional, Integral, and Derivative control remains the industry standard because of its simplicity, reliability, and effectiveness. PID controllers are found in industrial robots, autonomous vehicles, drones, robotic arms, and mobile robots. The proportional component reacts to current errors, the integral component compensates for accumulated errors, and the derivative component anticipates future trends. Together, these mechanisms provide smooth and stable control for a wide range of robotic systems.

As robotic applications become more complex, more advanced methods are required. Model Predictive Control (MPC) has emerged as one of the most powerful approaches for modern robotics. Unlike PID controllers, which react primarily to current errors, MPC predicts future system behavior over a planning horizon and computes optimal control actions while considering constraints. MPC is particularly valuable for autonomous vehicles, outdoor robots, drones, and high-speed robotic systems where safety, efficiency, and predictive behavior are critical.

Motion Control extends these concepts into the domain of physical movement. Motion control encompasses trajectory tracking, velocity regulation, steering control, locomotion control, manipulator control, and whole-body coordination. Whether controlling the wheels of an AMR, the joints of a robotic arm, or the balance of a humanoid robot, motion control ensures that planned trajectories are translated into smooth and accurate physical actions. Motion control systems often integrate kinematic models, dynamic models, actuator constraints, and sensor feedback to achieve high levels of precision.

Recent advances in artificial intelligence have introduced Learning-Based Control. Traditional controllers rely on mathematical models that may not fully capture the complexity of real-world environments. Learning-based approaches use machine learning, reinforcement learning, imitation learning, and neural network models to learn control policies directly from data. These methods allow robots to adapt to unknown conditions, improve performance through experience, and solve tasks that are difficult to model analytically. Learning-based control is becoming increasingly important in legged robots, dexterous manipulation, autonomous driving, and embodied AI systems.

Safety remains a fundamental requirement throughout all control architectures. Safe Control Systems ensure that robots remain stable and predictable even under failures, disturbances, or unexpected situations. Safety mechanisms include constraint enforcement, emergency stopping, collision avoidance, redundancy management, fault detection, and formal verification. Modern autonomous systems must satisfy increasingly strict safety requirements because they operate in close proximity to humans and critical infrastructure. Consequently, safety is not treated as a separate layer but as an integral component of the control architecture itself.

The evolution of robot control reflects the broader evolution of robotics. Early robots relied primarily on simple feedback loops and fixed programs. Modern robots integrate optimization, predictive modeling, machine learning, and world understanding into sophisticated control architectures capable of operating in complex, dynamic environments. Future control systems will increasingly combine classical control theory with AI-driven adaptation, enabling robots to learn, reason, and act with unprecedented autonomy.

Ultimately, robot control serves as the execution layer of embodied intelligence. It transforms perception into action, plans into motion, and decisions into real-world outcomes. As robotics continues to advance toward more general and intelligent systems, control will remain one of the most critical technologies enabling robots to interact safely, efficiently, and effectively with the physical world.

---

# How 11_Robot_Control Connects to the Entire Structure

Within the overall structure of \*Volume 04: Embodied AI and Robotics\*, Robot Control occupies a central position because it serves as the mechanism through which intelligence becomes physical action. It is not an isolated topic but rather a convergence point connecting perception, planning, learning, reasoning, and real-world deployment. In many ways, Robot Control is the operational heart of the entire robotics stack.

The connection begins with **Embodied Intelligence** and the **Perception-Action Loop**. Embodied intelligence emphasizes that cognition emerges through interaction with the physical world. The perception-action loop describes how sensing, decision-making, and action continuously influence one another. Robot control is the component that executes actions within this loop. Without control systems, perception would remain passive observation and planning would remain abstract reasoning. Control transforms cognitive outputs into physical behavior.

Robot Control is closely linked to **Robot Perception**, **Computer Vision**, **Object Detection**, **Object Tracking**, **Segmentation**, and **3D Vision**. These modules provide information about the environment, robot state, and surrounding objects. Control systems depend on this information to maintain stability, track trajectories, and avoid collisions. Conversely, the effectiveness of perception is often evaluated based on how well it supports downstream control performance.

The relationship between Robot Control and **SLAM and Mapping** is equally important. SLAM systems estimate robot pose and construct maps of the environment. These estimates become reference inputs for navigation and control algorithms. A localization error directly affects control accuracy, making tight integration between localization and control essential for autonomous operation.

Robot Control has particularly strong connections to **Path Planning**. Path planning determines where a robot should move, while control determines how it should move. Search-based planning, sampling-based planning, trajectory optimization, dynamic obstacle avoidance, and autonomous navigation all generate desired trajectories. Robot control systems track these trajectories while respecting physical constraints. In practice, planning and control form a hierarchical relationship in which planners generate goals and controllers execute them.

The connection becomes even stronger in **Reinforcement Learning for Robotics**. Reinforcement learning often learns control policies directly rather than generating separate plans. Learning-based control methods combine decision-making and execution into a unified framework. This area represents a major convergence between traditional control engineering and modern artificial intelligence.

Robot Control also forms a critical link to **World Models**. Predictive world models estimate future states of the environment and robot dynamics. Model Predictive Control is one of the clearest examples of this integration, using future predictions to optimize present actions. As world models become more sophisticated, control systems gain the ability to reason about future consequences before executing actions.

In **Multi-Agent Robotics**, control extends beyond individual robots to coordinated teams. Formation control, cooperative manipulation, swarm behavior, and distributed control systems enable multiple robots to act as a unified system. The control challenges become significantly more complex because actions must account for interactions among multiple agents.

For **Humanoid Robots**, Robot Control is one of the most difficult technical challenges. Bipedal locomotion, balance control, whole-body coordination, and dexterous manipulation require advanced dynamic control techniques. Similarly, in **Industrial Robotics**, precise motion control determines manufacturing accuracy and productivity. In **Autonomous Vehicles**, steering, braking, acceleration, and trajectory tracking are all control problems operating under strict safety constraints. In **Drones and UAVs**, flight stability depends entirely on high-performance control systems.

Robot Control is also tightly connected to **Edge AI for Robotics**, where control algorithms must operate within limited computational resources and strict real-time constraints. Low-latency execution is essential because delayed control commands can destabilize the system.

The relationship continues with **Robot Foundation Models** and **Embodied AGI**. Future robots may use foundation models to generate goals, plans, and high-level behaviors. However, regardless of how intelligent these systems become, they must ultimately rely on control systems to interact with the physical world. Control remains the final execution mechanism that converts abstract reasoning into real-world action.

Robot Control is further reinforced by **Digital Twins** and **Simulation** technologies. Simulated environments provide safe platforms for controller development, validation, and optimization before deployment. Sim2Real transfer techniques aim to bridge the gap between simulated control policies and real-world performance.

Finally, Robot Control connects directly to **Real-World Deployment**, **Human-Robot Interaction**, and **Future of Robotics**. Reliable deployment depends on robust control. Safe interaction with humans requires predictable control behavior. Future robotic systems will increasingly integrate classical control theory, optimization, machine learning, world models, and foundation models into unified architectures.

Viewed across the entire Embodied AI and Robotics volume, Robot Control acts as the critical execution layer that links perception, planning, intelligence, learning, and physical embodiment. It is the discipline that transforms knowledge into action and ultimately enables robots to function as autonomous agents in the real world.

# 11_Robot_Control -- 개요

로봇 제어(Robot Control)는 고수준의 의사결정, 계획, 의도를 실제 물리적 행동으로 변환하는 기술 분야이다. 인지(Perception)가 로봇이 세상을 이해하도록 만들고, 계획(Planning)이 로봇이 무엇을 해야 하는지를 결정한다면, 제어(Control)는 그 결정을 실제 세계에서 수행하는 역할을 담당한다. 즉, 로봇 제어는 지능과 물리적 움직임을 연결하는 다리와 같은 존재이다. 아무리 뛰어난 인지와 계획 알고리즘이 존재하더라도 효과적인 제어 시스템이 없다면 로봇은 신뢰성 있는 행동을 수행할 수 없다.

로봇 제어의 본질은 동적 시스템(Dynamic System)의 상태를 원하는 방향으로 유지하고 조절하는 것이다. 모든 로봇은 관성, 마찰, 구동기 한계, 외부 교란, 환경 변화와 같은 물리적 제약 아래에서 동작한다. 제어 알고리즘의 목적은 로봇이 목표 궤적을 정확히 따라가고, 안정성을 유지하며, 원하는 위치와 자세를 달성하고, 힘을 제어하며, 변화하는 환경에 적절히 대응하도록 만드는 것이다. 이를 위해 제어 시스템은 항상 목표 상태와 실제 상태를 비교하고, 오차를 줄이기 위한 보정 명령을 생성한다.

로봇 제어의 기초는 제어 이론(Control Theory)에 있다. 피드백 루프, 안정성 분석, 전달함수, 주파수 응답, 상태 공간 모델과 같은 개념들이 로봇 제어의 수학적 기반을 제공한다. 특히 피드백 제어는 외란과 불확실성을 보상할 수 있기 때문에 매우 중요하다. 시스템의 출력 상태를 지속적으로 측정하고 입력을 조정함으로써 로봇은 안정적이고 강인하게 동작할 수 있다. 이러한 원리는 현대 로봇 제어 구조의 핵심 토대가 된다.

가장 널리 사용되는 제어 방식은 PID 제어이다. 비례(Proportional), 적분(Integral), 미분(Derivative) 제어는 단순하면서도 강력한 성능을 제공하기 때문에 산업용 로봇, 자율주행차, 드론, 로봇팔, 이동로봇 등 거의 모든 분야에서 사용된다. 비례 항은 현재 오차에 반응하고, 적분 항은 누적 오차를 보상하며, 미분 항은 미래 변화를 예측한다. 이 세 요소의 조합은 안정적이고 부드러운 제어 성능을 제공한다.

그러나 로봇 시스템이 복잡해짐에 따라 보다 발전된 제어 기법이 필요하게 되었다. 대표적인 기술이 모델 예측 제어(Model Predictive Control, MPC)이다. MPC는 현재 오차에만 반응하는 PID와 달리 미래의 시스템 상태를 예측하고, 제약조건을 고려한 최적 제어 입력을 계산한다. 따라서 자율주행차, 실외 자율주행 로봇, 드론과 같은 고속 이동 시스템에서 매우 중요한 역할을 한다.

운동 제어(Motion Control)는 이러한 제어 개념을 실제 움직임에 적용하는 분야이다. 운동 제어는 궤적 추종, 속도 제어, 조향 제어, 보행 제어, 로봇팔 제어, 전신 협조 제어 등을 포함한다. AMR의 바퀴를 제어하든, 로봇팔의 관절을 제어하든, 휴머노이드의 균형을 유지하든, 운동 제어는 계획된 경로를 정확하고 부드러운 물리적 동작으로 변환한다. 이를 위해 운동학 모델, 동역학 모델, 구동기 특성, 센서 피드백이 함께 활용된다.

최근 인공지능 기술의 발전은 학습 기반 제어(Learning-Based Control)라는 새로운 패러다임을 만들어냈다. 전통적인 제어기는 수학적 모델에 의존하지만, 실제 환경의 복잡성을 완벽히 모델링하는 것은 어렵다. 이에 따라 머신러닝, 강화학습, 모방학습, 신경망을 이용하여 데이터로부터 직접 제어 정책을 학습하는 방법이 등장하였다. 이러한 기술은 미지의 환경에 적응하고 경험을 통해 성능을 향상시킬 수 있기 때문에 보행 로봇, 정교한 조작 작업, 자율주행, Embodied AI 분야에서 중요성이 점점 커지고 있다.

안전성은 모든 제어 구조에서 가장 중요한 요소 중 하나이다. 안전 제어 시스템(Safe Control Systems)은 센서 고장, 외부 충격, 예기치 못한 상황이 발생하더라도 로봇이 안정성과 예측 가능성을 유지하도록 보장한다. 이를 위해 제약조건 관리, 비상 정지, 충돌 방지, 중복성 설계, 고장 진단, 형식 검증 기술이 활용된다. 현대 로봇은 인간과 가까운 공간에서 활동하기 때문에 안전은 별도의 기능이 아니라 제어 시스템 자체에 내재되어야 하는 핵심 요소가 되었다.

로봇 제어의 발전 과정은 로봇공학의 발전 과정과도 일치한다. 초기 로봇은 단순한 피드백 루프와 고정 프로그램에 의존했지만, 현대 로봇은 최적화, 예측 모델링, 머신러닝, 월드 모델을 통합한 복합적인 제어 구조를 사용한다. 미래의 제어 시스템은 고전 제어 이론과 AI 기반 적응 기술을 융합하여 더욱 높은 수준의 자율성을 제공하게 될 것이다.

궁극적으로 로봇 제어는 Embodied Intelligence의 실행 계층이다. 인지를 행동으로, 계획을 움직임으로, 결정을 실제 결과로 변환하는 역할을 수행한다. 로봇이 물리적 세계와 안전하고 효율적으로 상호작용하기 위해서는 제어 기술이 반드시 필요하며, 앞으로도 로봇 지능의 핵심 구성 요소로 남게 될 것이다.

---

# Robot Control이 전체 구조와 연결되는 방식

Embodied AI and Robotics 전체 구조에서 Robot Control은 중앙 허브와 같은 역할을 수행한다. 이는 단순히 하나의 독립적인 기술 분야가 아니라 인지, 계획, 학습, 추론, 실제 배포를 연결하는 핵심 실행 계층이다. 다시 말해 로봇 제어는 전체 로봇 스택의 심장과 같은 위치를 차지한다.

가장 먼저 Robot Control은 Embodied Intelligence와 Perception-Action Loop와 직접 연결된다. Embodied Intelligence는 지능이 물리 세계와의 상호작용 속에서 형성된다고 설명하며, Perception-Action Loop는 인지와 행동이 반복적으로 연결되는 구조를 설명한다. 이 과정에서 실제 행동을 수행하는 주체가 바로 제어 시스템이다. 제어가 없다면 인지는 단순한 관찰에 머무르고 계획은 추상적인 계산에 불과하다.

Robot Control은 Robot Perception, Computer Vision, Object Detection, Object Tracking, Segmentation, Depth and 3D Vision과도 긴밀하게 연결된다. 이러한 기술들은 환경과 로봇 상태에 대한 정보를 제공하며, 제어 시스템은 이를 이용해 안정성을 유지하고 경로를 추종하며 충돌을 방지한다. 즉, 인지가 입력이라면 제어는 그 입력을 활용하여 실제 행동을 생성하는 출력 계층이다.

SLAM and Mapping과의 관계도 매우 중요하다. SLAM은 로봇의 위치와 지도를 제공하며, 제어기는 이 정보를 기반으로 목표 위치까지 정확하게 이동한다. 위치 추정 오차는 곧 제어 오차로 이어지기 때문에 두 기술은 강하게 결합되어 있다.

Robot Control은 Path Planning과 가장 밀접한 관계를 가진다. 경로 계획은 "어디로 갈 것인가"를 결정하고, 제어는 "어떻게 갈 것인가"를 결정한다. Search-Based Planning, Sampling-Based Planning, Trajectory Optimization, Dynamic Obstacle Avoidance, Autonomous Navigation은 모두 원하는 경로를 생성한다. 제어기는 이 경로를 실제 바퀴 회전, 조향, 가속, 감속 명령으로 변환한다. 따라서 계획과 제어는 계층적 구조를 형성한다.

Reinforcement Learning for Robotics에서는 제어와 학습의 경계가 더욱 모호해진다. 강화학습은 직접 제어 정책을 학습할 수 있기 때문에 의사결정과 제어를 하나의 통합된 프레임워크로 다룬다. 이는 전통적인 제어공학과 현대 AI가 융합되는 대표적인 사례이다.

World Models와의 연결도 중요하다. 월드 모델은 환경과 로봇의 미래 상태를 예측한다. 특히 MPC는 이러한 미래 예측 정보를 활용하여 현재의 최적 행동을 계산한다. 따라서 월드 모델이 발전할수록 제어 시스템은 더욱 지능적인 의사결정을 수행할 수 있다.

Multi-Agent Robotics에서는 여러 로봇이 협력하는 상황에서 제어 문제가 등장한다. 군집 로봇, 협업 로봇, 다중 로봇 편대 제어는 개별 로봇의 제어를 넘어 집단 전체의 행동을 조율하는 기술로 확장된다.

Humanoid Robots 분야에서는 제어가 가장 어려운 문제 중 하나이다. 이족 보행, 균형 유지, 전신 협조 제어, 정교한 손 조작은 모두 고급 동적 제어 기술을 필요로 한다. Industrial Robotics에서는 정밀 제어가 생산성과 품질을 결정한다. Autonomous Vehicles에서는 조향, 가감속, 차선 유지가 모두 제어 문제이며, Drones and UAVs에서는 비행 안정성 자체가 제어 시스템에 의해 결정된다.

Edge AI for Robotics와도 긴밀하게 연결된다. 제어는 실시간성이 매우 중요하기 때문에 제한된 컴퓨팅 자원 안에서도 빠르게 실행되어야 한다. 따라서 Edge AI 플랫폼은 제어 성능을 보장하는 핵심 인프라 역할을 한다.

Robot Foundation Models와 Embodied AGI가 발전하더라도 결국 물리 세계와 상호작용하려면 제어 시스템이 필요하다. Foundation Model이 목표와 계획을 생성하더라도 이를 실제 행동으로 변환하는 마지막 단계는 항상 제어가 담당한다.

Digital Twins와 Simulation 역시 제어 기술의 중요한 지원 도구이다. 시뮬레이션 환경은 제어기를 학습하고 검증하며 최적화할 수 있는 안전한 공간을 제공한다. Sim2Real 기술은 시뮬레이션에서 학습한 제어 정책을 실제 로봇으로 이전하는 핵심 기술이다.

마지막으로 Robot Control은 Real-World Deployment, Human-Robot Interaction, Future of Robotics와 직접 연결된다. 실제 환경에서의 신뢰성은 제어 품질에 의해 결정되며, 인간과의 안전한 상호작용 역시 예측 가능한 제어가 전제되어야 한다. 미래의 로봇은 고전 제어 이론, 최적화, 강화학습, 월드 모델, 파운데이션 모델을 통합한 형태로 발전할 것이며, Robot Control은 이러한 모든 기술을 실제 행동으로 연결하는 중심 축으로 남게 될 것이다.

결국 Robot Control은 Embodied AI and Robotics 전체 구조에서 인지, 계획, 학습, 추론, 실제 행동을 연결하는 실행 엔진이며, 로봇이 지식을 현실 세계의 행동으로 변환할 수 있게 만드는 핵심 기술이라고 할 수 있다.

##  

## 11.00 Control Theory Foundations

![](images/image1.png){width="7.268055555555556in" height="7.268055555555556in"}

Control Theory Foundations provide the mathematical and conceptual framework that enables robots, autonomous vehicles, drones, industrial machines, and intelligent systems to operate in a stable, predictable, and reliable manner. While modern robotics increasingly incorporates artificial intelligence, machine learning, and large-scale data-driven approaches, the underlying behavior of physical systems remains governed by the laws of dynamics and feedback. Control theory serves as the bridge between desired behavior and actual physical motion, allowing engineers to design systems that achieve specific objectives despite disturbances, uncertainty, and environmental changes. Within the Robot Control chapter, Control Theory Foundations establish the principles upon which all subsequent topics, including PID Control, Model Predictive Control, Motion Control, Learning-Based Control, and Safe Control Systems, are built.

At its core, control theory addresses a fundamental problem: how can a system be guided toward a desired state while continuously responding to changing conditions? Whether a robot arm is positioning an object, a drone is maintaining altitude, or an autonomous vehicle is following a lane, the control system must ensure that actual behavior closely matches intended behavior. This challenge arises because real-world systems are affected by noise, uncertainty, modeling errors, actuator limitations, and external disturbances. Control theory provides the mathematical tools necessary to understand, analyze, and regulate these systems.

The concept of a system is central to control theory. A system can be defined as any entity that receives inputs, processes them according to its internal dynamics, and produces outputs. In robotics, the system may be a motor, a robotic arm, a mobile robot, a drone, or an entire autonomous platform. Inputs typically include control commands such as voltage, torque, force, steering angle, or velocity commands, while outputs represent measurable states such as position, speed, acceleration, orientation, or force. The relationship between inputs and outputs defines the behavior of the system and becomes the primary object of control analysis.

One of the most important ideas in control theory is feedback. Feedback refers to the process of measuring the current state of a system and using that information to adjust future control actions. Without feedback, a system operates in an open-loop manner, meaning that actions are executed without considering their outcomes. Open-loop systems can perform adequately in highly predictable environments but are generally unable to compensate for disturbances or uncertainty. In contrast, closed-loop systems continuously monitor performance and correct deviations from desired behavior. Feedback is therefore one of the key reasons modern robots can operate reliably in dynamic and uncertain environments.

Error correction forms the basis of feedback control. The control system compares the desired state, often referred to as the reference or setpoint, with the measured state of the system. The difference between these two quantities is known as the error. Control algorithms generate corrective actions designed to reduce this error over time. The ability to continuously minimize error allows robots to achieve precise positioning, stable motion, accurate trajectory tracking, and robust interaction with the physical world.

Mathematical modeling is another fundamental component of control theory. To control a system effectively, it is necessary to understand how the system behaves under different conditions. Mathematical models provide representations of system dynamics using differential equations, difference equations, transfer functions, or state-space formulations. These models describe how inputs influence outputs and how the internal state of the system evolves over time. Accurate models enable engineers to predict system behavior, evaluate performance, and design effective controllers.

Transfer functions have historically played a major role in classical control theory. A transfer function describes the relationship between system inputs and outputs in the frequency domain. By transforming differential equations into algebraic expressions, transfer functions simplify the analysis of system dynamics. Engineers use transfer functions to study stability, transient response, frequency response, disturbance rejection, and controller design. Although modern robotics increasingly relies on state-space methods, transfer functions remain a valuable analytical tool for understanding system behavior.

State-space representation provides a more general framework for modeling dynamic systems. Instead of focusing solely on inputs and outputs, state-space models describe the internal state variables that fully characterize the system at any given moment. Position, velocity, acceleration, orientation, and other physical quantities may be included as state variables. State-space methods are particularly important for multi-input, multi-output systems and form the foundation of many advanced control techniques, including optimal control, estimation theory, and Model Predictive Control.

Stability is perhaps the most important concept in control theory. A control system is considered stable if small disturbances or errors do not cause the system to diverge uncontrollably. Stability determines whether a robot can maintain balance, follow trajectories, regulate speed, or perform tasks safely. Various mathematical techniques have been developed to analyze stability, including eigenvalue analysis, frequency-domain methods, Lyapunov theory, and nonlinear stability analysis. The study of stability is essential because even highly intelligent systems become unusable if they cannot maintain controlled behavior.

Transient response and steady-state performance are also central topics in control analysis. Transient response describes how a system reacts immediately after a change in input or environmental conditions. Characteristics such as rise time, settling time, overshoot, and oscillation determine how quickly and smoothly a system reaches its target state. Steady-state performance refers to the long-term behavior of the system after transient effects have disappeared. A well-designed control system must balance responsiveness with stability while minimizing long-term error.

Frequency-domain analysis provides another powerful perspective on system behavior. Rather than analyzing signals directly in the time domain, engineers examine how systems respond to different frequencies. Techniques such as Bode plots, Nyquist plots, and root locus analysis reveal important characteristics related to stability, robustness, and disturbance rejection. Frequency-domain methods remain widely used in industrial control systems, aerospace engineering, and robotics.

Robustness is increasingly important in modern control systems. Real-world environments rarely match idealized mathematical models. Sensors produce noise, actuators experience wear, loads change unexpectedly, and external disturbances occur continuously. A robust controller maintains acceptable performance despite such uncertainties. Robust control theory seeks to design systems that remain stable and effective even when operating conditions differ from model assumptions.

Nonlinear systems introduce additional complexity. Many robotic systems exhibit nonlinear behavior due to friction, saturation, contact interactions, flexible structures, aerodynamic effects, and changing dynamics. While classical control theory often assumes linear approximations, modern robotics increasingly requires nonlinear control methods. Feedback linearization, sliding mode control, adaptive control, and nonlinear optimization techniques have been developed to address these challenges.

Estimation theory is closely connected to control theory because controllers depend on accurate knowledge of system states. In practice, not all state variables can be measured directly. Estimation algorithms such as Kalman Filters, Extended Kalman Filters, Unscented Kalman Filters, and particle filters combine sensor measurements with system models to estimate hidden states. State estimation plays a critical role in autonomous navigation, robotics, aerospace systems, and intelligent vehicles.

Modern control theory extends beyond classical engineering approaches. Optimal control seeks to identify control actions that minimize cost functions related to energy consumption, tracking error, safety, or efficiency. Model Predictive Control incorporates future predictions into decision-making. Adaptive control allows systems to modify their behavior as conditions change. Learning-based control integrates machine learning and reinforcement learning with traditional control principles. These advances demonstrate how control theory continues to evolve alongside developments in robotics and artificial intelligence.

In the context of embodied intelligence, control theory serves as the final mechanism through which perception, reasoning, planning, and learning become physical action. Sensors provide information about the environment, planning systems generate desired trajectories, and control systems ensure that those trajectories are executed accurately and safely. As robots become more autonomous and intelligent, the importance of strong control foundations continues to grow. Regardless of future advances in AI, any machine interacting with the physical world must ultimately obey the principles of dynamics, feedback, stability, and control. For this reason, Control Theory Foundations remain one of the most essential subjects in robotics, autonomous systems, and embodied AI.

---

# 11_00 제어 이론 기초 (Control Theory Foundations)

## 한글 버전

제어 이론 기초(Control Theory Foundations)는 로봇, 자율주행차, 드론, 산업용 기계 및 지능형 시스템이 안정적이고 예측 가능하며 신뢰성 있게 동작할 수 있도록 하는 수학적·개념적 기반을 제공한다. 현대 로봇공학은 인공지능, 머신러닝, 데이터 기반 학습 기술을 적극적으로 활용하고 있지만, 실제 물리 시스템의 동작은 여전히 동역학과 피드백의 법칙에 의해 지배된다. 제어 이론은 원하는 행동과 실제 물리적 움직임 사이를 연결하는 다리 역할을 하며, 외란과 불확실성이 존재하는 환경에서도 시스템이 목표를 달성하도록 만든다. Robot Control 장에서 Control Theory Foundations는 PID 제어, 모델 예측 제어(MPC), 운동 제어, 학습 기반 제어, 안전 제어 시스템과 같은 모든 후속 주제의 기반이 되는 핵심 영역이다.

제어 이론이 다루는 가장 근본적인 질문은 "어떻게 시스템을 원하는 상태로 유도하면서도 변화하는 환경에 지속적으로 대응할 수 있는가?"이다. 로봇팔이 특정 위치에 물체를 배치하거나, 드론이 일정한 고도를 유지하거나, 자율주행차가 차선을 따라 주행할 때 모두 동일한 문제가 존재한다. 실제 시스템은 센서 노이즈, 모델링 오차, 외부 충격, 구동기 한계와 같은 다양한 불확실성의 영향을 받기 때문에 원하는 동작을 정확히 수행하기 어렵다. 제어 이론은 이러한 문제를 분석하고 해결하기 위한 수학적 도구를 제공한다.

제어 이론의 중심에는 시스템(System)이라는 개념이 존재한다. 시스템은 입력(Input)을 받아 내부 동역학에 따라 처리한 후 출력(Output)을 생성하는 대상이다. 로봇공학에서는 모터, 로봇팔, 이동 로봇, 드론, 또는 전체 자율주행 플랫폼이 시스템이 될 수 있다. 입력은 전압, 토크, 힘, 조향각, 속도 명령 등이 될 수 있으며, 출력은 위치, 속도, 가속도, 자세, 힘과 같은 측정 가능한 상태가 된다. 입력과 출력 사이의 관계가 시스템의 행동을 결정하며, 제어 이론은 바로 이 관계를 이해하고 조정하는 학문이다.

제어 이론에서 가장 중요한 개념 중 하나는 피드백(Feedback)이다. 피드백은 현재 시스템 상태를 측정하고 그 정보를 바탕으로 제어 명령을 수정하는 과정이다. 피드백이 없는 시스템은 개루프(Open-Loop) 시스템이라 하며, 결과를 확인하지 않고 명령을 수행한다. 이러한 방식은 단순한 환경에서는 동작할 수 있지만 외란이나 환경 변화에 대응하기 어렵다. 반면 폐루프(Closed-Loop) 시스템은 지속적으로 결과를 관찰하고 오차를 수정하기 때문에 훨씬 높은 안정성과 신뢰성을 제공한다. 현대 로봇이 복잡한 환경에서도 안정적으로 동작할 수 있는 가장 중요한 이유가 바로 피드백 제어이다.

피드백 제어의 핵심은 오차(Error) 보정이다. 제어 시스템은 목표 상태와 실제 상태를 비교하여 그 차이를 계산한다. 이 차이가 오차이며, 제어기는 오차를 줄이기 위한 보정 명령을 생성한다. 이러한 과정을 반복함으로써 로봇은 정밀한 위치 제어, 안정적인 이동, 정확한 경로 추종, 안전한 작업 수행이 가능해진다.

수학적 모델링 역시 제어 이론의 핵심 요소이다. 시스템을 효과적으로 제어하려면 시스템이 어떻게 동작하는지를 이해해야 한다. 이를 위해 미분방정식, 차분방정식, 전달함수, 상태공간 모델과 같은 수학적 표현이 사용된다. 이러한 모델은 입력이 출력에 어떤 영향을 미치는지, 그리고 시스템 내부 상태가 시간에 따라 어떻게 변화하는지를 설명한다. 정확한 모델은 성능 예측과 제어기 설계의 기초가 된다.

전달함수(Transfer Function)는 고전 제어 이론에서 매우 중요한 도구이다. 전달함수는 입력과 출력의 관계를 주파수 영역에서 표현하며, 복잡한 미분방정식을 보다 쉽게 분석할 수 있도록 해준다. 이를 통해 안정성, 응답 속도, 외란 제거 능력 등을 평가할 수 있다.

상태공간(State-Space) 표현은 보다 일반적인 시스템 모델링 방법이다. 입력과 출력뿐만 아니라 시스템 내부 상태를 직접 모델링한다. 위치, 속도, 가속도, 자세 등이 상태 변수로 표현되며, 이는 다입력-다출력 시스템을 분석하는 데 매우 효과적이다. 현대 제어 이론과 MPC의 수학적 기반 역시 상태공간 모델에 있다.

안정성(Stability)은 제어 이론에서 가장 중요한 개념이라 할 수 있다. 시스템이 작은 외란을 받더라도 제어 가능한 범위 내에서 동작을 유지할 수 있어야 한다. 로봇의 균형 유지, 드론의 비행 안정성, 자율주행차의 차선 유지 모두 안정성에 의존한다. 이를 분석하기 위해 고유값 분석, 주파수 응답 분석, Lyapunov 안정성 이론, 비선형 안정성 분석 등이 활용된다.

과도 응답(Transient Response)과 정상 상태 성능(Steady-State Performance)도 중요한 평가 요소이다. 과도 응답은 목표 상태가 변경되었을 때 시스템이 어떻게 반응하는지를 나타내며, 상승 시간, 정착 시간, 오버슈트, 진동 등이 주요 지표가 된다. 정상 상태 성능은 시간이 충분히 지난 후 최종적으로 얼마나 정확하게 목표를 유지하는지를 나타낸다.

주파수 영역 분석(Frequency-Domain Analysis)은 시스템의 특성을 이해하는 또 다른 방법이다. Bode Plot, Nyquist Plot, Root Locus와 같은 기법을 통해 안정성과 강인성을 평가할 수 있으며, 산업 제어와 항공우주 시스템에서 널리 활용된다.

강인성(Robustness)은 현대 제어 시스템에서 점점 더 중요해지고 있다. 실제 환경은 이상적인 수학 모델과 다르기 때문에 센서 노이즈, 부품 마모, 하중 변화, 환경 변화 등이 항상 존재한다. 강인 제어는 이러한 불확실성 속에서도 안정적인 성능을 유지하도록 설계된다.

비선형 시스템(Nonlinear Systems)은 더욱 복잡한 문제를 제시한다. 마찰, 포화 효과, 접촉, 공기역학적 영향 등으로 인해 많은 로봇 시스템은 비선형 특성을 가진다. 이를 해결하기 위해 피드백 선형화, 슬라이딩 모드 제어, 적응 제어, 비선형 최적화 기법이 개발되었다.

상태 추정(State Estimation)은 제어와 밀접하게 연결되어 있다. 모든 상태를 직접 측정할 수 없기 때문에 Kalman Filter, Extended Kalman Filter, Unscented Kalman Filter, Particle Filter와 같은 추정 알고리즘이 사용된다. 이러한 기술은 자율주행, 드론, 이동 로봇의 위치 추정과 자세 추정에 핵심적인 역할을 한다.

현대 제어 이론은 전통적인 제어를 넘어 최적 제어, 적응 제어, MPC, 학습 기반 제어로 발전하고 있다. 최적 제어는 에너지 소비나 추종 오차를 최소화하는 제어 입력을 찾고, MPC는 미래 상태를 예측하여 최적 행동을 결정한다. 적응 제어는 환경 변화에 따라 스스로 파라미터를 조정하며, 학습 기반 제어는 머신러닝과 강화학습을 통해 새로운 제어 정책을 학습한다.

Embodied Intelligence 관점에서 제어 이론은 인지, 추론, 계획, 학습이 실제 행동으로 전환되는 마지막 단계이다. 센서는 환경 정보를 제공하고, 계획기는 목표 경로를 생성하며, 제어기는 이를 실제 움직임으로 변환한다. 앞으로 AI 기술이 아무리 발전하더라도 물리 세계와 상호작용하는 모든 기계는 결국 동역학, 피드백, 안정성, 제어의 원리를 따라야 한다. 따라서 제어 이론 기초는 로봇공학, 자율 시스템, Embodied AI에서 가장 중요한 기초 학문 중 하나로 남게 될 것이다.

##  

## 11.01 PID Control

![](images/image2.png){width="7.268055555555556in" height="7.268055555555556in"}

PID Control, which stands for Proportional-Integral-Derivative Control, is the most widely used feedback control method in engineering and robotics. Despite the rapid growth of advanced control techniques such as Model Predictive Control, Reinforcement Learning, Adaptive Control, and Learning-Based Control, PID remains the dominant control strategy in industrial automation and robotic systems because of its simplicity, reliability, interpretability, and effectiveness. From industrial robot arms and autonomous mobile robots to drones, self-driving vehicles, manufacturing equipment, and aerospace systems, PID controllers continue to provide stable and predictable control performance. Within the Robot Control chapter, PID Control represents the practical realization of classical control theory and serves as the foundation for understanding more advanced control architectures.

The primary objective of a PID controller is to minimize the difference between a desired state and the actual state of a system. This difference is known as the control error. Every physical system experiences deviations from desired behavior due to disturbances, modeling inaccuracies, sensor noise, changing loads, or environmental uncertainty. The PID controller continuously monitors this error and generates corrective actions that drive the system toward the target state. By constantly adjusting control inputs based on observed behavior, PID control creates a closed-loop system capable of maintaining stability and accuracy.

The origin of PID control can be traced back to the early development of automatic control systems in industrial processes. Long before the emergence of modern computers, engineers sought methods for regulating temperature, pressure, speed, and position in mechanical and electrical systems. The PID structure emerged as a simple yet powerful solution capable of handling a wide variety of dynamic systems. Over time, PID became one of the most extensively studied and implemented control algorithms in engineering history.

The term PID refers to three distinct control components: Proportional, Integral, and Derivative control. Each component contributes a unique corrective behavior that addresses a specific aspect of system performance. The combination of these three mechanisms enables PID controllers to achieve stability, responsiveness, and accuracy simultaneously.

The proportional component generates a control action proportional to the current error. If the error becomes large, the controller produces a correspondingly large correction. This behavior allows the system to react immediately to deviations from the desired state. In robotic systems, proportional control acts as the primary driving force that pushes the system toward its target. However, proportional control alone often cannot completely eliminate steady-state error. If the proportional gain is set too low, the response becomes sluggish. If it is set too high, oscillations and instability may occur.

The integral component addresses this limitation by accumulating error over time. Even small persistent errors gradually build up within the integral term, causing the controller to generate additional corrective action. As a result, the integral component eliminates steady-state error and improves long-term accuracy. For example, a mobile robot following a trajectory may experience a small constant disturbance due to uneven terrain. The integral term compensates for this disturbance by continuously increasing corrective effort until the error disappears. While highly effective, excessive integral action can lead to overshoot and oscillatory behavior, a phenomenon commonly known as integral windup.

The derivative component predicts future behavior by measuring the rate of change of the error. Rather than reacting solely to current error, derivative control anticipates how the error is evolving. If the error is changing rapidly, the derivative term generates a damping effect that slows the system and reduces overshoot. This predictive behavior improves stability and smoothness, particularly in systems with fast dynamics. In robotic applications, derivative control often helps suppress oscillations and enhances trajectory tracking performance. However, derivative control is sensitive to sensor noise because noise can appear as rapid changes in measured signals.

The mathematical representation of PID control combines these three components into a single control law. The proportional term responds to present error, the integral term accounts for past error, and the derivative term predicts future error. This unique combination allows PID controllers to incorporate information from the past, present, and future simultaneously. Such a balance is one of the key reasons why PID control remains remarkably effective across a broad range of applications.

Tuning is one of the most important aspects of PID implementation. The performance of a PID controller depends heavily on the selection of three gain parameters: proportional gain, integral gain, and derivative gain. Poorly tuned parameters can result in slow response, excessive oscillation, instability, or poor tracking accuracy. Engineers use various tuning methods to determine suitable gain values. Classical approaches include manual tuning, trial-and-error adjustment, and the Ziegler-Nichols method. Modern approaches employ optimization algorithms, system identification techniques, machine learning methods, and automatic tuning procedures.

Understanding the trade-offs among the three gains is essential. Increasing proportional gain generally improves responsiveness but may reduce stability. Increasing integral gain improves accuracy but may increase overshoot and oscillation. Increasing derivative gain enhances damping and stability but may amplify sensor noise. Successful PID design requires balancing these competing effects to achieve the desired performance objectives.

PID controllers are widely used in motion control systems. In robotic manipulators, PID controllers regulate joint positions, velocities, and torques. In autonomous mobile robots, they control wheel speeds, steering angles, heading orientation, and trajectory tracking. In drones, PID controllers stabilize roll, pitch, yaw, and altitude. In autonomous vehicles, PID algorithms contribute to steering control, speed regulation, lane following, and trajectory execution. Because these systems operate continuously in dynamic environments, the robustness and simplicity of PID control remain highly valuable.

Cascade control architectures frequently employ multiple PID controllers operating at different hierarchical levels. For example, a drone may use an outer-loop position controller, an intermediate velocity controller, and an inner-loop attitude controller. Each layer relies on PID control while addressing different dynamic timescales. Such hierarchical control structures allow complex robotic systems to achieve high performance using relatively simple control algorithms.

Although PID controllers are traditionally associated with linear systems, they are often applied successfully to nonlinear robotic systems as well. Through local linearization, gain scheduling, and adaptive tuning, PID controllers can maintain acceptable performance across varying operating conditions. This flexibility has contributed significantly to their widespread adoption in robotics.

The limitations of PID control become apparent when dealing with highly complex, nonlinear, constrained, or predictive tasks. PID controllers do not explicitly account for future constraints, optimize long-term objectives, or incorporate detailed system models. As robotic systems become increasingly autonomous, advanced control methods such as Model Predictive Control and Learning-Based Control are often introduced to complement or replace traditional PID approaches. Nevertheless, many advanced controllers still rely on PID principles at lower levels of the control hierarchy.

In modern robotics, PID control remains deeply integrated into hardware and software architectures. Motor drivers, embedded controllers, flight controllers, industrial automation systems, and ROS-based robotic platforms frequently include PID loops as core components. Even when sophisticated AI algorithms handle perception, planning, and decision-making, the final execution layer often depends on PID control to achieve smooth and stable physical motion.

From the perspective of embodied intelligence, PID control represents one of the earliest and most successful examples of closed-loop interaction between perception and action. Sensors provide measurements of the system state, controllers generate corrective actions, actuators execute those actions, and the resulting behavior is measured again. This continuous cycle embodies the fundamental principle of feedback-driven intelligence. While future robotic systems may increasingly incorporate AI, world models, reinforcement learning, and foundation models, PID control will likely remain a critical building block because of its simplicity, reliability, and proven effectiveness in controlling physical systems.

---

# 11_01 PID 제어 (PID Control)

## 한글 버전

PID 제어(Proportional-Integral-Derivative Control)는 공학과 로봇공학 분야에서 가장 널리 사용되는 피드백 제어 방식이다. 최근에는 모델 예측 제어(MPC), 강화학습 기반 제어, 적응 제어, 학습 기반 제어와 같은 고급 기법들이 발전하고 있지만, PID 제어는 단순성, 신뢰성, 해석 가능성, 그리고 뛰어난 실용성 덕분에 여전히 산업 현장의 표준 제어 방식으로 사용되고 있다. 산업용 로봇팔, 자율주행 로봇, 드론, 자율주행차, 생산 설비, 항공우주 시스템에 이르기까지 PID 제어는 안정적이고 예측 가능한 제어 성능을 제공한다. Robot Control 장에서 PID 제어는 고전 제어 이론의 가장 대표적인 구현 방식이며, 이후 등장하는 MPC, Motion Control, Learning-Based Control 등을 이해하기 위한 핵심 기반이 된다.

PID 제어의 가장 중요한 목적은 목표 상태와 실제 상태 사이의 차이를 최소화하는 것이다. 이 차이를 오차(Error)라고 한다. 실제 시스템은 외란, 모델링 오차, 센서 노이즈, 하중 변화, 환경 변화 등의 영향을 받기 때문에 항상 목표 상태에서 벗어날 가능성이 존재한다. PID 제어기는 이러한 오차를 지속적으로 관찰하고 보정 명령을 생성하여 시스템을 목표 상태로 유도한다. 이 과정은 폐루프(Closed-Loop) 구조를 형성하며 안정성과 정확성을 제공한다.

PID 제어의 역사는 초기 산업 자동화 시대로 거슬러 올라간다. 온도, 압력, 속도, 위치를 자동으로 제어하기 위한 방법이 필요했고, PID 구조는 단순하면서도 강력한 해결책으로 자리 잡았다. 이후 수십 년 동안 연구와 실용화가 이루어지면서 오늘날 가장 널리 사용되는 제어 알고리즘이 되었다.

PID라는 이름은 비례(Proportional), 적분(Integral), 미분(Derivative)이라는 세 가지 제어 요소에서 유래한다. 각각의 요소는 서로 다른 역할을 수행하며, 이들의 조합을 통해 안정성, 응답성, 정확성을 동시에 달성할 수 있다.

비례 제어(Proportional Control)는 현재 오차에 비례하는 제어 입력을 생성한다. 오차가 크면 큰 제어 명령을 생성하고, 오차가 작으면 작은 명령을 생성한다. 이는 시스템이 목표 상태를 향해 빠르게 움직이도록 만드는 핵심 동력 역할을 한다. 그러나 비례 제어만으로는 정상 상태 오차(Steady-State Error)를 완전히 제거하기 어렵다. 또한 비례 이득이 너무 크면 진동과 불안정성이 발생할 수 있다.

적분 제어(Integral Control)는 이러한 문제를 해결하기 위해 과거 오차를 누적한다. 작은 오차라도 장시간 지속되면 적분 값이 커지게 되고, 이를 기반으로 추가적인 보정 명령을 생성한다. 결과적으로 정상 상태 오차를 제거할 수 있으며 장기적인 정확성을 향상시킨다. 예를 들어 이동 로봇이 울퉁불퉁한 지형 때문에 지속적으로 한쪽으로 치우친다면 적분 항이 이를 보상하게 된다. 하지만 적분 이득이 지나치게 크면 오버슈트와 진동이 발생할 수 있으며 이를 적분 와인드업(Integral Windup)이라고 한다.

미분 제어(Derivative Control)는 오차의 변화율을 이용하여 미래를 예측하는 역할을 한다. 현재 오차뿐 아니라 오차가 얼마나 빠르게 변하는지를 고려하여 제어 입력을 생성한다. 오차가 급격히 증가하면 이를 미리 감지하여 제동 효과를 제공하고 과도한 오버슈트를 방지한다. 따라서 미분 제어는 시스템의 안정성과 부드러운 응답을 향상시킨다. 특히 드론이나 고속 이동 로봇과 같이 빠른 응답이 필요한 시스템에서 중요하다. 다만 센서 노이즈에 매우 민감하다는 단점이 있다.

PID 제어는 이 세 가지 요소를 하나의 제어 법칙으로 통합한다. 비례 항은 현재를, 적분 항은 과거를, 미분 항은 미래를 반영한다. 따라서 PID 제어기는 과거, 현재, 미래의 정보를 동시에 활용하는 매우 독특한 구조를 가진다. 이것이 PID가 다양한 시스템에서 뛰어난 성능을 보이는 중요한 이유 중 하나이다.

PID 제어의 성능은 파라미터 튜닝(Tuning)에 크게 의존한다. 비례 이득(Kp), 적분 이득(Ki), 미분 이득(Kd)을 적절히 설정해야 한다. 잘못된 튜닝은 응답 지연, 진동, 불안정성, 추종 오차 증가를 초래할 수 있다. 전통적으로는 수동 조정, 시행착오 방식, Ziegler-Nichols 방법이 사용되었으며, 최근에는 최적화 알고리즘, 시스템 식별, 머신러닝 기반 자동 튜닝 기법도 활용되고 있다.

세 가지 이득은 서로 상충되는 특성을 가진다. 비례 이득을 증가시키면 응답 속도는 빨라지지만 안정성이 감소할 수 있다. 적분 이득을 증가시키면 정확성은 향상되지만 오버슈트가 증가할 수 있다. 미분 이득을 증가시키면 안정성은 좋아지지만 노이즈에 민감해질 수 있다. 따라서 PID 설계의 핵심은 이러한 요소들의 균형을 맞추는 것이다.

PID 제어는 다양한 운동 제어 시스템에 적용된다. 로봇팔에서는 관절 위치, 속도, 토크를 제어하며, 이동 로봇에서는 바퀴 속도, 조향각, 방향 제어에 사용된다. 드론에서는 Roll, Pitch, Yaw, 고도를 안정적으로 유지하는 데 활용된다. 자율주행차에서는 속도 제어, 조향 제어, 차선 추종, 경로 추종 등에 사용된다.

복잡한 로봇 시스템에서는 여러 개의 PID 제어기를 계층적으로 구성하는 경우가 많다. 예를 들어 드론은 위치 제어기, 속도 제어기, 자세 제어기가 계층적으로 연결되어 동작한다. 각 계층은 서로 다른 시간 스케일을 담당하며, 이를 통해 높은 성능을 달성할 수 있다.

PID는 본래 선형 시스템을 대상으로 설계되었지만 실제로는 비선형 시스템에도 널리 사용된다. 선형화 기법, Gain Scheduling, 적응형 튜닝 등을 활용하면 다양한 동작 조건에서도 안정적인 성능을 유지할 수 있다. 이러한 유연성은 PID가 로봇공학에서 오랫동안 사용되는 이유 중 하나이다.

물론 PID에는 한계도 존재한다. 미래 제약조건을 고려하지 못하고, 장기 최적화를 수행할 수 없으며, 복잡한 시스템 모델을 활용하지 않는다. 따라서 고도의 자율성이 요구되는 시스템에서는 MPC나 학습 기반 제어가 함께 사용되거나 PID를 대체하기도 한다. 그럼에도 불구하고 많은 고급 제어 시스템은 여전히 하위 계층에서 PID 원리를 활용한다.

현대 로봇공학에서 PID 제어는 하드웨어와 소프트웨어 전반에 깊이 통합되어 있다. 모터 드라이버, 임베디드 제어기, 비행 제어기, 산업 자동화 장비, ROS 기반 로봇 플랫폼 대부분이 PID 루프를 포함하고 있다. AI가 인지와 계획을 담당하더라도 실제 물리적 움직임의 최종 실행 단계는 PID가 담당하는 경우가 매우 많다.

Embodied Intelligence 관점에서 PID 제어는 인지와 행동이 연결되는 가장 대표적인 폐루프 구조이다. 센서는 현재 상태를 측정하고, 제어기는 보정 명령을 생성하며, 액추에이터는 이를 실행한다. 이후 결과가 다시 측정되어 다음 제어에 반영된다. 이러한 순환 구조는 피드백 기반 지능의 가장 기본적인 형태라고 할 수 있다. 미래에 AI와 월드 모델, 강화학습, 파운데이션 모델이 더욱 발전하더라도 PID 제어는 단순성, 신뢰성, 검증된 성능 덕분에 오랫동안 로봇 제어의 핵심 구성 요소로 남아 있을 것이다.

##  

## 11.02 Model Predictive Control

![](images/image3.png){width="7.268055555555556in" height="7.268055555555556in"}

Model Predictive Control (MPC) is one of the most advanced and influential control methodologies in modern robotics, autonomous systems, aerospace engineering, industrial automation, and intelligent transportation. Unlike traditional feedback controllers such as PID, which primarily react to current errors, MPC explicitly predicts future system behavior and optimizes control actions over a finite prediction horizon. This predictive capability allows MPC to handle complex dynamic systems, multiple objectives, operational constraints, and uncertain environments more effectively than many conventional control techniques. As robotics evolves toward higher levels of autonomy and intelligence, MPC has emerged as a critical technology for enabling safe, efficient, and reliable decision-making in real-world environments.

The fundamental idea behind Model Predictive Control is straightforward yet powerful. Instead of generating control actions solely based on the current system state, MPC uses a mathematical model of the system to predict how the system will behave in the future. At each control cycle, the controller estimates future states over a specified prediction horizon, evaluates possible control actions, and selects the sequence of actions that minimizes a predefined cost function while satisfying operational constraints. Only the first control action from the optimized sequence is applied to the system. Once new sensor measurements become available, the optimization process is repeated. This strategy is known as the receding horizon principle and forms the foundation of MPC.

The predictive nature of MPC distinguishes it from classical feedback control. Traditional controllers often respond only after an error has occurred. In contrast, MPC attempts to anticipate future events before they happen. For example, an autonomous vehicle approaching a sharp turn can begin reducing speed before reaching the curve. A mobile robot navigating through dynamic obstacles can predict future collisions and adjust its trajectory proactively. A drone encountering changing wind conditions can anticipate future deviations and compensate before instability develops. This ability to look ahead enables MPC to achieve smoother, safer, and more efficient control behavior.

Mathematical modeling plays a central role in MPC. The controller requires a model that describes how the system evolves over time. These models are typically represented using state-space equations, which define relationships between system states, control inputs, and outputs. Depending on the application, the model may be linear or nonlinear, deterministic or stochastic, and physics-based or data-driven. The quality of the model directly influences prediction accuracy and overall controller performance. Consequently, system identification and model development are critical components of successful MPC implementation.

One of the greatest strengths of MPC is its ability to explicitly handle constraints. Real-world robotic systems operate under numerous physical and operational limitations. Motors have maximum torque limits, batteries have energy constraints, steering systems have angle restrictions, and robots must avoid collisions with obstacles. Traditional controllers often struggle to incorporate such constraints directly. MPC treats constraints as part of the optimization problem, ensuring that generated control actions remain feasible and safe. This capability is particularly important in autonomous robotics, where violating constraints can result in system failure or unsafe behavior.

The optimization process lies at the heart of MPC. At each time step, the controller solves an optimization problem that seeks to minimize a cost function. The cost function typically includes terms related to tracking error, control effort, energy consumption, smoothness of motion, safety margins, and task objectives. By balancing these competing factors, MPC generates control actions that achieve desired performance while respecting system limitations. The resulting behavior often appears more intelligent and deliberate than conventional reactive control methods.

Trajectory tracking is one of the most common applications of MPC in robotics. Robots frequently need to follow predefined paths while maintaining accuracy and stability. MPC continuously predicts future trajectory deviations and computes corrective actions that minimize tracking errors. Because it considers future states rather than only current errors, MPC often produces smoother trajectories with reduced oscillation and improved robustness. This capability is particularly valuable for autonomous vehicles, outdoor mobile robots, drones, and industrial automation systems operating in dynamic environments.

Autonomous navigation represents another major application area. Modern navigation systems require continuous interaction among perception, localization, path planning, obstacle avoidance, and control. MPC naturally integrates these functions by considering environmental information during optimization. Dynamic obstacles, road boundaries, vehicle dynamics, and mission objectives can all be incorporated into the predictive planning process. As a result, MPC serves as both a planning and control framework, bridging the gap between high-level decision-making and low-level execution.

In autonomous driving, MPC has become one of the most widely adopted advanced control methods. Self-driving vehicles must simultaneously maintain lane position, regulate speed, avoid obstacles, satisfy passenger comfort requirements, and obey traffic rules. These objectives often conflict with one another. MPC provides a systematic framework for balancing multiple objectives while ensuring safe vehicle operation. Many commercial and research autonomous driving platforms rely heavily on MPC for lateral and longitudinal vehicle control.

MPC is equally important in aerial robotics. Drones operate in highly dynamic environments where rapid changes in position, orientation, and external disturbances are common. Predictive control enables drones to maintain stability while executing aggressive maneuvers, tracking complex trajectories, and compensating for wind disturbances. The ability to incorporate dynamic constraints directly into the optimization process makes MPC particularly attractive for high-performance flight control systems.

Industrial robotics has also benefited significantly from MPC. Robotic manipulators often perform tasks that require precise motion while avoiding collisions and respecting actuator limits. MPC allows robotic arms to optimize movement trajectories while considering joint constraints, force limitations, and workspace restrictions. This capability improves efficiency, accuracy, and safety in manufacturing environments.

One of the challenges associated with MPC is computational complexity. Unlike PID controllers, which require relatively simple calculations, MPC must solve an optimization problem repeatedly at every control cycle. As system complexity increases, computational demands can grow substantially. Historically, this limitation restricted MPC to slow industrial processes and high-end control systems. However, advances in computing hardware, numerical optimization algorithms, parallel processing, GPUs, and edge AI platforms have dramatically expanded the range of applications where MPC can be deployed in real time.

Several variations of MPC have been developed to address different application requirements. Linear MPC assumes linear system dynamics and offers computational efficiency. Nonlinear MPC accommodates more realistic system behavior but requires more complex optimization. Robust MPC explicitly considers uncertainty and disturbances. Stochastic MPC incorporates probabilistic predictions and risk assessment. Economic MPC focuses on optimizing operational efficiency rather than simply tracking reference trajectories. These variants demonstrate the flexibility and adaptability of the MPC framework.

Recent developments in artificial intelligence have begun influencing MPC research. Machine learning techniques are increasingly used to improve system modeling, predict environmental dynamics, and accelerate optimization. Neural networks can serve as predictive models, while reinforcement learning can complement MPC by providing adaptive decision-making capabilities. The combination of model-based control and data-driven learning represents one of the most promising directions for future robotic systems.

MPC is particularly relevant within the context of embodied intelligence. Embodied AI systems must continuously interact with dynamic environments while balancing safety, efficiency, and task objectives. Predictive reasoning is a fundamental aspect of intelligent behavior. Humans rarely react purely to current circumstances; instead, they anticipate future outcomes and adjust actions accordingly. MPC embodies a similar principle by incorporating future predictions directly into control decisions. This predictive capability brings robotic systems closer to intelligent and adaptive behavior.

The relationship between MPC and world models is becoming increasingly important. World models provide predictions about future environmental states, while MPC uses these predictions to optimize actions. As world models become more sophisticated, MPC can leverage richer representations of future scenarios, enabling higher levels of autonomy. Future autonomous robots may integrate perception, world modeling, planning, and predictive control into unified architectures capable of reasoning across multiple time horizons.

Despite the emergence of learning-based control approaches, MPC remains one of the most trusted control methodologies for safety-critical systems. Its transparent optimization framework, explicit handling of constraints, mathematical guarantees, and strong theoretical foundations make it highly attractive for applications where reliability is essential. Autonomous vehicles, aerospace systems, industrial robots, medical devices, and advanced autonomous platforms continue to rely on MPC because it offers a balance between intelligence, predictability, and safety.

As robotics advances toward increasingly complex and autonomous systems, Model Predictive Control is expected to play an even larger role. Future developments in computational hardware, optimization theory, artificial intelligence, and world modeling will further enhance MPC capabilities. Rather than replacing traditional control methods entirely, MPC will likely serve as a central component within hierarchical control architectures, coordinating perception, planning, prediction, and action. In this sense, MPC represents one of the clearest examples of how modern control theory is evolving toward intelligent, predictive, and embodied robotic systems.

---

# 11_02 모델 예측 제어 (Model Predictive Control)

## 한글 버전

모델 예측 제어(Model Predictive Control, MPC)는 현대 로봇공학, 자율 시스템, 항공우주 공학, 산업 자동화, 지능형 교통 시스템에서 가장 영향력 있는 고급 제어 기법 중 하나이다. PID와 같은 전통적인 피드백 제어기가 현재의 오차에 주로 반응하는 반면, MPC는 시스템의 미래 동작을 예측하고 이를 바탕으로 최적의 제어 입력을 계산한다. 이러한 예측 능력 덕분에 MPC는 복잡한 동적 시스템, 다중 목표, 다양한 제약조건, 불확실한 환경을 효과적으로 다룰 수 있다. 로봇이 점점 더 높은 수준의 자율성과 지능을 요구받게 되면서 MPC는 안전하고 효율적이며 신뢰성 있는 의사결정을 가능하게 하는 핵심 기술로 자리 잡고 있다.

MPC의 기본 개념은 매우 직관적이다. 현재 상태만 보고 제어 명령을 생성하는 것이 아니라, 시스템 모델을 이용하여 미래 상태를 예측한다. 각 제어 주기마다 컨트롤러는 일정한 예측 구간(Prediction Horizon)에 대해 미래 상태를 계산하고, 가능한 제어 입력들을 평가한 후 비용 함수(Cost Function)를 최소화하는 최적의 제어 시퀀스를 찾는다. 그러나 실제로는 이 시퀀스 전체를 적용하지 않고 첫 번째 제어 입력만 시스템에 적용한다. 이후 새로운 센서 데이터가 들어오면 동일한 최적화 과정을 다시 수행한다. 이를 Receding Horizon 방식이라고 하며 MPC의 핵심 원리이다.

MPC가 기존 제어기와 구별되는 가장 큰 특징은 미래를 고려한다는 점이다. 전통적인 제어기는 문제가 발생한 이후에 대응하는 경우가 많지만, MPC는 미래의 상황을 예측하여 미리 행동한다. 예를 들어 자율주행차가 급커브를 향해 이동하고 있다면 MPC는 커브에 도달하기 전에 감속을 시작할 수 있다. 이동 로봇은 미래의 충돌 가능성을 예측하여 사전에 경로를 수정할 수 있으며, 드론은 바람의 영향을 예측하여 자세 변화를 미리 보정할 수 있다. 이러한 예측 능력은 보다 부드럽고 안전하며 효율적인 제어를 가능하게 한다.

MPC에서 수학적 모델은 매우 중요한 역할을 한다. 시스템이 시간에 따라 어떻게 변화하는지를 설명하는 모델이 필요하며, 일반적으로 상태공간(State-Space) 모델이 사용된다. 모델은 선형 또는 비선형일 수 있으며, 물리 기반 모델일 수도 있고 데이터 기반 모델일 수도 있다. 예측의 정확성은 모델의 정확성에 크게 의존하기 때문에 시스템 식별(System Identification)과 모델 개발은 MPC 설계의 핵심 과정이다.

MPC의 가장 큰 장점 중 하나는 제약조건을 직접 다룰 수 있다는 점이다. 실제 로봇 시스템은 다양한 물리적 한계를 가진다. 모터 토크 한계, 배터리 에너지 제한, 조향각 제한, 충돌 회피 요구사항 등이 대표적이다. 전통적인 제어기는 이러한 제약을 간접적으로 처리하는 경우가 많지만, MPC는 최적화 문제 내부에 제약조건을 포함하여 항상 안전하고 실행 가능한 제어 입력을 생성한다. 이는 자율주행 로봇과 같은 안전 필수 시스템에서 매우 중요한 특성이다.

최적화 과정은 MPC의 중심 요소이다. 컨트롤러는 매 시점마다 비용 함수를 최소화하는 최적 제어 입력을 계산한다. 비용 함수에는 추종 오차, 제어 에너지, 이동의 부드러움, 안전 거리, 작업 목표 등이 포함될 수 있다. 이러한 요소들을 균형 있게 고려함으로써 MPC는 단순히 목표를 따라가는 것이 아니라 전반적인 성능을 최적화한다.

궤적 추종(Trajectory Tracking)은 MPC의 대표적인 활용 분야이다. 로봇은 종종 미리 정의된 경로를 정확하게 따라가야 한다. MPC는 미래의 경로 오차를 예측하고 이를 최소화하는 제어 입력을 생성한다. 현재 오차뿐 아니라 미래 상태까지 고려하기 때문에 진동이 적고 부드러운 움직임을 제공한다. 이러한 특성은 자율주행차, 실외 자율주행 로봇, 드론, 산업용 자동화 시스템에서 매우 중요하다.

자율 내비게이션 역시 MPC의 주요 응용 분야이다. 현대 내비게이션 시스템은 인지, 위치 추정, 경로 계획, 장애물 회피, 제어가 긴밀하게 연결되어 있다. MPC는 이러한 요소를 하나의 최적화 프레임워크 안에 통합할 수 있다. 동적 장애물, 도로 경계, 차량 동역학, 임무 목표 등을 동시에 고려할 수 있기 때문에 계획과 제어를 연결하는 강력한 도구가 된다.

자율주행차 분야에서 MPC는 가장 널리 사용되는 고급 제어 기법 중 하나이다. 자율주행차는 차선 유지, 속도 조절, 장애물 회피, 승차감 유지, 교통 법규 준수 등 여러 목표를 동시에 만족해야 한다. MPC는 이러한 다중 목표를 체계적으로 최적화할 수 있는 프레임워크를 제공한다.

드론에서도 MPC는 중요한 역할을 한다. 드론은 위치, 자세, 속도가 빠르게 변하는 환경에서 동작하기 때문에 예측 제어의 장점이 크게 발휘된다. 특히 강풍과 같은 외란에 대응하면서도 고속 기동을 수행할 수 있다는 점이 큰 장점이다.

산업용 로봇에서도 MPC는 널리 활용된다. 로봇팔은 정밀한 움직임을 수행하면서 동시에 관절 제한과 충돌 회피를 고려해야 한다. MPC는 이러한 제약을 최적화 과정에 포함시켜 효율적이고 안전한 작업 수행을 가능하게 한다.

MPC의 주요 단점은 계산 복잡성이다. PID가 간단한 수식 계산만 수행하는 반면, MPC는 매 제어 주기마다 최적화 문제를 해결해야 한다. 따라서 계산량이 크며 과거에는 고가의 산업 시스템에서만 사용되는 경우가 많았다. 그러나 최근에는 CPU, GPU, Edge AI 플랫폼, 병렬 처리 기술이 발전하면서 실시간 MPC 적용이 가능해지고 있다.

응용 분야에 따라 다양한 MPC 변형도 개발되었다. Linear MPC는 계산 효율성이 높고, Nonlinear MPC는 보다 현실적인 동작을 모델링할 수 있다. Robust MPC는 불확실성을 고려하며, Stochastic MPC는 확률 기반 의사결정을 지원한다. Economic MPC는 단순 추종보다 운영 효율성 최적화에 초점을 둔다.

최근 인공지능 기술은 MPC 연구에도 영향을 미치고 있다. 머신러닝은 시스템 모델을 개선하고 환경 변화를 예측하는 데 활용된다. 신경망은 예측 모델 역할을 수행할 수 있으며, 강화학습은 MPC와 결합하여 적응적 의사결정을 제공할 수 있다. 이러한 데이터 기반 접근과 모델 기반 제어의 결합은 미래 로봇 제어의 중요한 방향으로 평가받고 있다.

Embodied Intelligence 관점에서 MPC는 매우 중요한 의미를 가진다. 지능형 시스템은 단순히 현재에 반응하는 것이 아니라 미래를 예측하고 행동해야 한다. 인간 역시 현재 상황만 보고 행동하지 않고 미래 결과를 고려한다. MPC는 이러한 예측 기반 사고를 제어 시스템에 구현한 대표적인 사례라고 할 수 있다.

또한 MPC는 World Model과의 연계가 점점 중요해지고 있다. 월드 모델은 미래 환경 상태를 예측하고, MPC는 그 예측 결과를 바탕으로 최적의 행동을 계산한다. 향후 월드 모델이 더욱 발전하면 MPC는 더욱 풍부한 미래 정보를 활용하여 높은 수준의 자율성을 구현할 수 있을 것이다.

비록 학습 기반 제어 기술이 발전하고 있지만, MPC는 여전히 안전 필수 시스템에서 가장 신뢰받는 제어 기법 중 하나이다. 명확한 최적화 구조, 제약조건 처리 능력, 수학적 안정성, 높은 해석 가능성 덕분에 자율주행차, 항공우주 시스템, 산업용 로봇, 의료기기 등에서 널리 사용되고 있다.

앞으로 로봇 시스템이 더욱 복잡하고 지능적으로 발전할수록 MPC의 중요성은 더욱 커질 것으로 예상된다. 향후에는 AI, 월드 모델, 최적화 이론, 고성능 컴퓨팅과 결합되어 지능형 예측 제어의 중심 기술로 발전할 것이다. MPC는 단순한 제어 알고리즘을 넘어 인지, 예측, 계획, 실행을 연결하는 차세대 지능형 로봇 시스템의 핵심 구성 요소로 자리매김할 것이다.

##  

## 11.03 Motion Control

![](images/image4.png){width="7.268055555555556in" height="7.268055555555556in"}

Motion Control is the discipline within robotics and automation that transforms planned movements into precise physical actions. While path planning determines where a robot should go and high-level decision-making determines what the robot should accomplish, motion control is responsible for ensuring that the robot moves accurately, smoothly, safely, and efficiently. Motion control serves as the critical bridge between planning and execution, converting abstract trajectories into motor commands, actuator signals, and coordinated physical motion. In modern robotics, motion control is one of the most fundamental technologies because it directly influences accuracy, stability, energy efficiency, safety, and overall system performance.

The fundamental objective of motion control is to ensure that a robot follows a desired trajectory while maintaining stability and respecting physical constraints. A trajectory may describe positions, velocities, accelerations, orientations, or forces over time. The motion control system continuously compares the desired trajectory with the robot's actual state and generates corrective actions that minimize deviations. This process occurs repeatedly at high frequencies, often hundreds or thousands of times per second, enabling robots to respond rapidly to disturbances and environmental changes.

Motion control is built upon the principles of feedback control. Sensors continuously measure the state of the robot, including position, velocity, acceleration, orientation, and force. Controllers process this information and determine the appropriate control actions required to achieve the desired motion. Actuators then execute these commands, producing movement in motors, wheels, joints, propellers, or other mechanical components. This closed-loop process forms the foundation of nearly all robotic motion systems.

One of the most important concepts in motion control is trajectory tracking. Trajectory tracking refers to the ability of a robot to follow a predefined path while minimizing tracking error. The desired trajectory may be generated by a path planner, navigation system, manipulation planner, or task planner. The motion controller ensures that the robot remains as close as possible to this reference trajectory despite external disturbances, model inaccuracies, and changing operating conditions. High-quality trajectory tracking is essential for autonomous vehicles, industrial robots, drones, mobile robots, and humanoid systems.

Motion control systems operate within the constraints imposed by robot kinematics and dynamics. Kinematics describes the geometric relationships between motion variables without considering forces. Forward kinematics determines the position of a robot given its joint states, while inverse kinematics determines the required joint states for achieving a desired position. Dynamics extends this analysis by incorporating forces, torques, masses, inertia, friction, and external loads. Effective motion control requires understanding both kinematic and dynamic behavior because physical systems cannot move instantaneously or without limitations.

In robotic manipulators, motion control governs the movement of joints and end-effectors. A robot arm performing assembly, welding, painting, or pick-and-place operations must follow highly precise trajectories. Small errors can lead to defective products, collisions, or task failures. Motion controllers coordinate multiple joints simultaneously while accounting for mechanical coupling, payload variations, and workspace constraints. Advanced manipulator control often combines trajectory planning, inverse kinematics, dynamic compensation, and feedback control to achieve sub-millimeter accuracy.

For mobile robots, motion control focuses on navigation and locomotion. Wheeled robots must regulate wheel velocities, steering angles, acceleration, and heading direction. Differential-drive robots, Ackermann-steered vehicles, omnidirectional platforms, and tracked vehicles each present unique control challenges. Motion controllers must ensure smooth path following while minimizing wheel slip, oscillations, and energy consumption. Autonomous mobile robots operating in warehouses, hospitals, factories, and outdoor environments rely heavily on robust motion control for safe navigation.

Autonomous vehicles represent one of the most demanding applications of motion control. Self-driving cars must continuously regulate steering, braking, acceleration, and trajectory tracking while responding to dynamic traffic conditions. Motion controllers must account for vehicle dynamics, tire forces, road friction, passenger comfort, and safety requirements. Modern autonomous driving systems frequently employ advanced techniques such as Model Predictive Control to achieve stable and predictable vehicle behavior.

Aerial robots introduce additional complexity because flight systems are inherently unstable. Drones must continuously control roll, pitch, yaw, and altitude while compensating for wind disturbances and aerodynamic effects. Flight controllers often operate at very high update frequencies to maintain stability. Motion control is therefore central to all UAV operations, from simple hovering to aggressive maneuvers and autonomous missions.

Legged robots present some of the most challenging motion control problems in robotics. Walking, running, jumping, climbing, and balancing require continuous coordination among multiple joints while maintaining dynamic stability. Unlike wheeled robots, legged robots experience frequent changes in contact conditions and support geometry. Motion controllers must account for ground reaction forces, body dynamics, balance constraints, and environmental interactions. Advances in motion control have enabled humanoid robots and quadruped robots to achieve increasingly natural and agile locomotion.

Motion control is closely related to trajectory generation. Before a controller can track a trajectory, the trajectory itself must be feasible. Trajectory generation algorithms create smooth motion profiles that satisfy velocity, acceleration, jerk, and dynamic constraints. Abrupt changes in motion can damage mechanical components, increase energy consumption, and reduce stability. Consequently, trajectory generation and motion control are often integrated into a unified framework that balances performance and safety.

Feedforward control is commonly combined with feedback control in motion systems. Feedback controllers correct errors after they occur, whereas feedforward controllers anticipate required actions based on system models. By combining both approaches, motion controllers can achieve faster responses and reduced tracking errors. Feedforward compensation is particularly valuable when accurate system models are available.

Motion control also benefits from model-based techniques. Dynamic models enable controllers to predict future behavior and compensate for known physical effects such as gravity, inertia, friction, and actuator dynamics. Computed torque control, inverse dynamics control, and Model Predictive Control are examples of model-based motion control methods. These approaches often provide superior performance compared to purely reactive controllers.

In recent years, artificial intelligence has begun influencing motion control. Learning-Based Control uses machine learning algorithms to improve controller performance, adapt to changing conditions, and handle environments that are difficult to model analytically. Reinforcement learning enables robots to learn motion strategies through trial and error, while imitation learning allows robots to replicate expert demonstrations. These approaches are increasingly used in locomotion, manipulation, and autonomous navigation.

Motion control plays a critical role in human-robot interaction. Robots operating alongside humans must move safely, predictably, and comfortably. Excessively aggressive or jerky motions can create safety risks and reduce user trust. Modern collaborative robots incorporate force control, compliance control, impedance control, and adaptive motion control to enable safe physical interaction with humans.

Safety remains a fundamental concern in all motion control systems. Motion controllers must prevent collisions, respect operational limits, and respond appropriately to failures. Emergency stop systems, safety monitoring, constraint enforcement, and fault detection mechanisms are often integrated into motion control architectures. In safety-critical applications such as medical robotics, autonomous vehicles, and industrial automation, rigorous validation and verification procedures are essential.

Simulation has become an increasingly important tool for motion control development. Platforms such as Isaac Sim, Gazebo, MuJoCo, Webots, and digital twin environments allow engineers to test controllers under diverse conditions before deployment. Simulation accelerates development, reduces risk, and enables large-scale training for learning-based controllers.

Within the broader robotics stack, motion control occupies a unique position. It directly connects perception, localization, planning, learning, and actuation. Sensors provide information about the environment, planners generate desired trajectories, and motion controllers transform those trajectories into physical actions. In this sense, motion control serves as the execution engine of embodied intelligence.

As robotics advances toward greater autonomy, motion control continues to evolve. Future systems will increasingly integrate classical control theory, model-based optimization, machine learning, world models, and adaptive reasoning. Rather than acting as isolated controllers, motion control systems will become intelligent components capable of predicting future events, adapting to uncertainty, and coordinating with higher-level cognitive processes. Motion control will therefore remain one of the most essential technologies enabling robots to interact effectively with the physical world.

---

# 11_03 운동 제어 (Motion Control)

## 한글 버전

운동 제어(Motion Control)는 로봇공학과 자동화 분야에서 계획된 움직임을 실제 물리적 동작으로 변환하는 핵심 기술이다. 경로 계획(Path Planning)이 로봇이 어디로 이동해야 하는지를 결정하고, 의사결정 시스템이 무엇을 해야 하는지를 결정한다면, 운동 제어는 그 계획을 정확하고 부드럽고 안전한 움직임으로 실행하는 역할을 담당한다. 즉, 운동 제어는 계획과 실행을 연결하는 다리이며, 추상적인 궤적을 실제 모터 명령과 액추에이터 동작으로 변환하는 기술이다. 현대 로봇 시스템에서 운동 제어는 정확도, 안정성, 에너지 효율성, 안전성, 전체 성능을 결정하는 가장 중요한 요소 중 하나이다.

운동 제어의 기본 목표는 로봇이 원하는 궤적(Trajectory)을 정확하게 따라가도록 만드는 것이다. 궤적은 시간에 따른 위치, 속도, 가속도, 자세, 힘 등의 변화를 의미한다. 운동 제어 시스템은 목표 궤적과 실제 상태를 지속적으로 비교하고, 오차를 최소화하기 위한 보정 명령을 생성한다. 이러한 과정은 초당 수백에서 수천 번 반복되며, 이를 통해 로봇은 외란과 환경 변화에 신속하게 대응할 수 있다.

운동 제어는 피드백 제어 원리에 기반한다. 센서는 위치, 속도, 가속도, 자세, 힘과 같은 상태 정보를 측정하고, 제어기는 이를 바탕으로 적절한 제어 명령을 계산한다. 액추에이터는 이 명령을 실행하여 실제 움직임을 생성한다. 이러한 폐루프 구조는 거의 모든 로봇 운동 시스템의 핵심이다.

운동 제어에서 가장 중요한 개념 중 하나는 궤적 추종(Trajectory Tracking)이다. 궤적 추종은 로봇이 계획된 경로를 정확하게 따라가도록 만드는 기술이다. 계획된 경로는 내비게이션 시스템, 조작 계획기, 작업 계획기 등에 의해 생성된다. 운동 제어기는 외란, 모델 오차, 환경 변화가 존재하더라도 목표 궤적과 실제 궤적 사이의 오차를 최소화한다. 이는 자율주행차, 산업용 로봇, 드론, 이동 로봇, 휴머노이드 로봇에서 필수적인 기능이다.

운동 제어는 로봇의 운동학(Kinematics)과 동역학(Dynamics)에 의해 제한된다. 운동학은 힘을 고려하지 않고 위치와 자세의 관계를 다루며, 정기구학(Forward Kinematics)과 역기구학(Inverse Kinematics)을 포함한다. 동역학은 질량, 관성, 마찰, 토크, 외부 힘을 포함하여 실제 움직임을 설명한다. 효과적인 운동 제어를 위해서는 운동학과 동역학을 모두 이해해야 한다.

로봇팔(Manipulator)에서는 운동 제어가 관절과 말단효과기(End-Effector)의 움직임을 제어한다. 조립, 용접, 도장, 피킹 작업을 수행하는 로봇은 매우 정밀한 궤적을 따라야 한다. 작은 오차도 품질 저하나 충돌로 이어질 수 있기 때문에 여러 관절을 동시에 제어하면서 하중 변화와 작업 공간 제약을 고려해야 한다.

이동 로봇에서는 운동 제어가 이동성과 내비게이션의 핵심이 된다. 바퀴 속도, 조향각, 가속도, 방향 제어를 수행하며 차동구동(Differential Drive), Ackermann 조향, 전방향 이동 플랫폼, 무한궤도 차량 등 각각의 플랫폼에 맞는 제어가 필요하다. 창고, 병원, 공장, 실외 환경에서 동작하는 AMR은 안정적인 운동 제어 없이는 안전한 이동이 불가능하다.

자율주행차는 운동 제어가 가장 중요하게 적용되는 분야 중 하나이다. 차량은 조향, 제동, 가속, 경로 추종을 지속적으로 수행해야 하며, 교통 상황과 노면 상태도 고려해야 한다. 승차감과 안전성까지 고려해야 하기 때문에 MPC와 같은 고급 제어 기법이 널리 사용된다.

드론은 본질적으로 불안정한 시스템이기 때문에 더욱 정교한 운동 제어가 필요하다. Roll, Pitch, Yaw, 고도를 지속적으로 제어해야 하며, 바람과 공기역학적 영향도 보상해야 한다. 따라서 비행 제어기는 매우 높은 주기로 동작하며 안정성을 유지한다.

보행 로봇은 운동 제어 측면에서 가장 어려운 분야 중 하나이다. 걷기, 달리기, 점프, 균형 유지와 같은 동작은 수많은 관절과 접촉 상태를 동시에 고려해야 한다. 특히 휴머노이드와 사족보행 로봇은 지면 반력과 동적 균형을 실시간으로 계산해야 하므로 고급 운동 제어 기술이 필요하다.

운동 제어는 궤적 생성(Trajectory Generation)과도 밀접하게 연결된다. 제어기가 궤적을 추종하려면 먼저 실행 가능한 궤적이 생성되어야 한다. 궤적 생성 알고리즘은 속도, 가속도, Jerk 제한을 고려하여 부드러운 움직임을 만든다. 급격한 움직임은 기계적 손상을 유발하고 에너지 효율을 저하시킬 수 있기 때문에 매우 중요하다.

운동 제어에서는 피드포워드 제어(Feedforward Control)와 피드백 제어(Feedback Control)가 함께 사용되는 경우가 많다. 피드백은 발생한 오차를 수정하고, 피드포워드는 시스템 모델을 기반으로 필요한 제어 입력을 미리 계산한다. 두 방식을 결합하면 응답 속도와 정확성을 크게 향상시킬 수 있다.

모델 기반 제어(Model-Based Control) 역시 중요한 역할을 한다. 동역학 모델을 활용하면 중력, 관성, 마찰과 같은 물리적 효과를 미리 보상할 수 있다. Computed Torque Control, Inverse Dynamics Control, MPC 등이 대표적인 예이다.

최근에는 인공지능 기술이 운동 제어에도 적용되고 있다. 학습 기반 제어는 머신러닝과 강화학습을 활용하여 제어 성능을 향상시키고 환경 변화에 적응할 수 있도록 한다. 특히 보행 로봇과 조작 로봇에서 강화학습 기반 운동 제어가 활발히 연구되고 있다.

운동 제어는 인간-로봇 상호작용(HRI)에서도 중요한 역할을 한다. 사람과 함께 작업하는 협동 로봇은 안전하고 예측 가능한 움직임을 제공해야 한다. 이를 위해 힘 제어, 순응 제어(Compliance Control), 임피던스 제어(Impedance Control)와 같은 기술이 활용된다.

안전성은 운동 제어의 핵심 요소이다. 충돌 방지, 비상 정지, 제약조건 관리, 고장 감지 기능이 운동 제어 구조에 포함되어야 한다. 특히 의료 로봇, 자율주행차, 산업용 로봇과 같은 안전 필수 시스템에서는 엄격한 검증이 요구된다.

시뮬레이션 역시 운동 제어 개발에서 중요한 역할을 한다. Isaac Sim, Gazebo, MuJoCo, Webots, Digital Twin 환경은 실제 배포 이전에 다양한 조건에서 제어기를 검증할 수 있도록 지원한다. 이를 통해 개발 비용과 위험을 줄일 수 있다.

로봇 전체 구조에서 운동 제어는 인지, 위치 추정, 계획, 학습, 액추에이션을 연결하는 실행 계층이다. 센서는 환경 정보를 제공하고, 계획기는 목표 궤적을 생성하며, 운동 제어기는 이를 실제 움직임으로 변환한다. 따라서 운동 제어는 Embodied Intelligence의 실행 엔진이라 할 수 있다.

앞으로 로봇이 더욱 지능화될수록 운동 제어 역시 발전할 것이다. 미래의 운동 제어는 고전 제어 이론, 최적화, 머신러닝, 월드 모델, 적응형 추론을 통합하는 방향으로 발전할 것이다. 단순한 제어기가 아니라 미래를 예측하고 환경 변화에 적응하며 상위 인지 시스템과 협력하는 지능형 실행 계층으로 진화하게 될 것이다. 결국 운동 제어는 로봇이 물리 세계와 상호작용하는 능력을 결정하는 핵심 기술로서 계속해서 중요한 위치를 차지할 것이다.

##  

## 11.04 Learning Based Control

![](images/image5.png){width="7.268055555555556in" height="7.268055555555556in"}

Learning-Based Control is an emerging paradigm in robotics and autonomous systems that combines control theory with machine learning to create controllers capable of adapting, improving, and generalizing through experience. Traditional control methods such as PID Control, Model Predictive Control, and other model-based approaches rely heavily on mathematical representations of system dynamics. While these methods have achieved remarkable success across industrial automation, aerospace systems, autonomous vehicles, and robotics, they often struggle when operating in highly complex, uncertain, or poorly modeled environments. Learning-Based Control addresses these limitations by enabling robots to learn control policies directly from data, experience, interaction, or demonstration.

The motivation behind Learning-Based Control arises from the fact that real-world environments are often far more complicated than mathematical models can accurately describe. Physical systems contain nonlinear dynamics, changing environmental conditions, unknown disturbances, sensor noise, mechanical wear, and unpredictable interactions. Constructing precise models for every possible situation is often impractical or impossible. Humans overcome similar challenges not by relying exclusively on mathematical models but by learning through experience. Learning-Based Control seeks to bring this capability to robotic systems by allowing them to acquire control strategies through data-driven learning processes.

At its core, Learning-Based Control aims to learn a mapping between observations and actions. Instead of explicitly programming every behavior, engineers provide data, objectives, rewards, demonstrations, or experiences that allow the system to discover effective control policies autonomously. The resulting controller can often adapt to situations that were not explicitly anticipated during design. This flexibility represents one of the most significant advantages of learning-based approaches compared with traditional fixed-parameter controllers.

One of the earliest forms of Learning-Based Control emerged through adaptive control systems. Adaptive controllers modify their internal parameters in response to changing system behavior. While classical adaptive control relies on mathematical adaptation laws, it established the principle that controllers can improve performance over time. Modern machine learning methods extend this concept by allowing controllers to learn complex nonlinear relationships directly from large datasets.

Supervised learning represents one of the most straightforward approaches to Learning-Based Control. In this framework, a dataset containing observations and corresponding control actions is collected from expert demonstrations, simulations, or previous system operation. A machine learning model is then trained to predict appropriate control actions given current observations. Neural networks, decision trees, support vector machines, and other learning algorithms can be used for this purpose. Once trained, the model functions as a controller capable of generating actions in real time.

Imitation learning extends supervised learning by focusing specifically on learning from expert behavior. Humans, professional operators, or high-performance controllers provide demonstrations that serve as training data. The robot learns to mimic these behaviors without requiring explicit programming of control rules. Imitation learning has proven highly effective in robotic manipulation, autonomous driving, drone navigation, and humanoid locomotion. Because learning occurs from expert examples, imitation learning often achieves useful performance with significantly less training time than reinforcement learning.

Reinforcement Learning has become one of the most influential approaches within Learning-Based Control. Unlike supervised learning, reinforcement learning does not require labeled examples of correct actions. Instead, the robot learns through trial and error by interacting with its environment. Actions that improve performance receive positive rewards, while undesirable actions receive penalties. Over time, the controller learns a policy that maximizes cumulative reward. Reinforcement learning has demonstrated remarkable success in locomotion, robotic manipulation, game-playing agents, autonomous navigation, and complex decision-making tasks.

The concept of a policy is central to reinforcement learning-based control. A policy defines how the robot selects actions based on its current state or observations. Traditional control systems often derive policies through analytical design. In reinforcement learning, policies emerge through optimization and experience. Deep neural networks are frequently used to represent policies because they can capture highly complex relationships between sensory inputs and control outputs.

Deep Reinforcement Learning combines reinforcement learning with deep neural networks, enabling robots to operate in high-dimensional environments. Cameras, LiDARs, force sensors, and other perception systems generate enormous amounts of data that are difficult to process using traditional methods. Deep learning enables controllers to extract meaningful representations from these inputs and learn sophisticated control behaviors. This approach has enabled robots to learn walking, running, jumping, grasping, and navigation behaviors that would be extremely difficult to program manually.

Learning-Based Control is particularly valuable for nonlinear systems. Traditional control methods often rely on simplifying assumptions that approximate nonlinear systems as linear. While these approximations can be effective, they may fail under highly dynamic or uncertain conditions. Learning-based methods can learn directly from observed behavior without requiring explicit linearization. As a result, they can capture complex dynamics that are difficult to model analytically.

Simulation plays a crucial role in modern Learning-Based Control. Training robots directly in the real world is often expensive, slow, and potentially unsafe. Simulation environments such as Isaac Sim, MuJoCo, Gazebo, Webots, and digital twins provide safe and scalable platforms for learning. Robots can perform millions of simulated interactions, generating large amounts of experience without risking hardware damage. Once learning is complete, the resulting policies can be transferred to physical robots through Sim-to-Real techniques.

Sim-to-Real transfer remains one of the most important challenges in Learning-Based Control. Simulation environments can never perfectly replicate reality. Differences in dynamics, sensor noise, friction, lighting conditions, and environmental variability create what is known as the reality gap. Researchers have developed techniques such as domain randomization, system identification, adaptive learning, and robust training to reduce this gap and improve transfer performance.

Model-Based Reinforcement Learning combines the strengths of learning and prediction. Rather than relying solely on trial-and-error exploration, the system learns a model of the environment and uses that model to predict future outcomes. This approach often improves learning efficiency because fewer interactions are required to achieve competent performance. Model-Based Reinforcement Learning shares conceptual similarities with Model Predictive Control, as both approaches leverage future predictions to guide decision-making.

Human-robot interaction provides another important application area for Learning-Based Control. Robots operating alongside humans must adapt to individual preferences, changing tasks, and uncertain environments. Learning enables robots to personalize behaviors, improve collaboration, and respond more naturally to human intentions. Adaptive manipulation, assistive robotics, collaborative manufacturing, and service robotics all benefit from learning-based approaches.

Learning-Based Control is also transforming robotic manipulation. Grasping, object handling, assembly, and dexterous manipulation often involve contact-rich interactions that are difficult to model accurately. Learning-based controllers can acquire manipulation skills directly from experience, allowing robots to handle diverse objects and adapt to varying conditions. This capability is particularly important for warehouse automation, industrial robotics, and household service robots.

In autonomous vehicles, Learning-Based Control contributes to perception-driven driving policies, trajectory generation, adaptive decision-making, and complex behavioral planning. While safety-critical systems still rely heavily on model-based controllers, learning-based components increasingly assist with high-level decision-making and environment interpretation. The integration of learning and traditional control is expected to become increasingly important as autonomous systems become more sophisticated.

Safety remains one of the greatest challenges for Learning-Based Control. Unlike classical controllers, whose behavior can often be analyzed mathematically, learned controllers may exhibit unpredictable responses in unfamiliar situations. Ensuring safety, stability, reliability, and explainability remains an active area of research. Techniques such as safe reinforcement learning, constrained optimization, formal verification, uncertainty estimation, and hybrid control architectures are being developed to address these concerns.

Hybrid control architectures represent a promising direction for future robotics. Rather than replacing traditional controllers entirely, learning-based components are integrated with model-based control systems. Classical controllers provide stability and safety guarantees, while learning algorithms provide adaptability and performance improvements. This combination leverages the strengths of both approaches while mitigating their weaknesses.

The rise of foundation models and embodied AI is creating new opportunities for Learning-Based Control. Large-scale robotic datasets, multimodal learning systems, and Vision-Language-Action models enable robots to learn from vast amounts of experience. Future robots may acquire control skills through large-scale pretraining and subsequently adapt those skills to specific tasks. This approach parallels the evolution of large language models in artificial intelligence and represents a major shift in how robotic control systems are developed.

From the perspective of embodied intelligence, Learning-Based Control represents a transition from engineered behavior to learned behavior. Traditional controllers execute behaviors designed by human engineers, whereas learning-based systems acquire behaviors through interaction with the world. This capability enables robots to improve continuously, adapt to new situations, and generalize beyond predefined scenarios. As robotics advances toward more autonomous, flexible, and intelligent systems, Learning-Based Control is expected to become one of the most important technologies bridging artificial intelligence and physical action.

---

# 11_04 학습 기반 제어 (Learning-Based Control)

## 한글 버전

학습 기반 제어(Learning-Based Control)는 제어 이론과 머신러닝을 결합하여 로봇이 경험을 통해 스스로 적응하고 성능을 향상시키며 새로운 상황에 일반화할 수 있도록 만드는 제어 패러다임이다. PID 제어, 모델 예측 제어(MPC)와 같은 전통적인 제어 기법은 시스템의 수학적 모델에 크게 의존한다. 이러한 방법은 산업 자동화, 항공우주, 자율주행차, 로봇공학에서 큰 성공을 거두었지만, 복잡하고 불확실하며 정확한 모델링이 어려운 환경에서는 한계를 가진다. 학습 기반 제어는 데이터를 활용하여 제어 정책(Control Policy)을 직접 학습함으로써 이러한 문제를 해결하고자 한다.

학습 기반 제어가 등장한 이유는 실제 환경이 수학적 모델만으로 완벽하게 설명될 수 없기 때문이다. 실제 시스템에는 비선형 동역학, 환경 변화, 미지의 외란, 센서 노이즈, 기계 마모, 예측 불가능한 상호작용이 존재한다. 모든 상황을 수학적으로 모델링하는 것은 사실상 불가능하다. 인간은 이러한 문제를 경험을 통해 학습하며 해결한다. 학습 기반 제어는 로봇에게도 이러한 학습 능력을 부여하는 것을 목표로 한다.

학습 기반 제어의 핵심은 관측(Observation)과 행동(Action) 사이의 관계를 학습하는 것이다. 전통적인 제어 방식처럼 모든 규칙을 직접 설계하는 대신, 데이터와 경험을 통해 효과적인 행동 전략을 스스로 발견한다. 이를 통해 설계 시 예상하지 못했던 상황에도 적응할 수 있는 유연성을 확보할 수 있다.

초기의 학습 기반 제어는 적응 제어(Adaptive Control)에서 시작되었다. 적응 제어는 시스템의 특성이 변할 때 제어기의 내부 파라미터를 자동으로 조정한다. 현대 머신러닝 기반 제어는 이러한 개념을 확장하여 복잡한 비선형 관계를 데이터로부터 직접 학습할 수 있도록 발전하였다.

지도학습(Supervised Learning)은 가장 직관적인 학습 기반 제어 방법이다. 전문가의 조작 데이터나 기존 제어기의 동작 데이터를 수집한 후, 관측값과 제어 명령의 관계를 학습한다. 학습된 모델은 새로운 상황에서도 적절한 제어 입력을 생성할 수 있다. 신경망, 결정 트리, 서포트 벡터 머신 등이 활용될 수 있다.

모방학습(Imitation Learning)은 전문가의 행동을 따라 배우는 방법이다. 사람이나 고성능 제어기가 수행한 행동을 데이터로 사용하여 로봇이 동일한 행동을 수행하도록 학습한다. 자율주행, 드론 비행, 로봇 조작, 휴머노이드 보행 등에서 매우 효과적인 방법으로 사용된다. 전문가 데이터를 활용하기 때문에 강화학습보다 학습 시간이 짧고 안정적으로 초기 성능을 확보할 수 있다는 장점이 있다.

강화학습(Reinforcement Learning)은 학습 기반 제어에서 가장 영향력 있는 기술 중 하나이다. 강화학습은 정답 데이터를 제공하지 않는다. 대신 로봇이 환경과 상호작용하면서 시행착오를 통해 학습한다. 좋은 행동에는 보상을 주고 나쁜 행동에는 패널티를 부여함으로써 누적 보상을 최대화하는 정책을 학습한다. 이러한 방식은 보행 로봇, 로봇 조작, 자율 내비게이션, 게임 AI 등 다양한 분야에서 성공을 거두고 있다.

강화학습에서 정책(Policy)은 현재 상태를 기반으로 어떤 행동을 선택할지를 결정하는 함수이다. 전통적인 제어에서는 정책을 수학적으로 설계하지만, 강화학습에서는 경험을 통해 정책이 스스로 형성된다. 특히 심층신경망은 복잡한 상태-행동 관계를 표현할 수 있기 때문에 정책 표현에 널리 사용된다.

심층 강화학습(Deep Reinforcement Learning)은 강화학습과 딥러닝을 결합한 기술이다. 카메라, LiDAR, 힘 센서와 같은 고차원 센서 데이터를 직접 처리하면서 복잡한 행동을 학습할 수 있다. 이를 통해 걷기, 달리기, 점프, 물체 집기, 자율주행과 같은 고난도 작업이 가능해졌다.

학습 기반 제어는 비선형 시스템에서 특히 강력한 성능을 보인다. 전통적인 제어기는 비선형 시스템을 선형으로 근사하는 경우가 많지만, 학습 기반 방법은 실제 데이터를 통해 복잡한 비선형 특성을 직접 학습할 수 있다. 따라서 모델링이 어려운 시스템에서도 높은 성능을 달성할 수 있다.

시뮬레이션은 학습 기반 제어의 핵심 인프라이다. 실제 로봇에서 학습을 수행하는 것은 비용이 많이 들고 위험할 수 있다. Isaac Sim, MuJoCo, Gazebo, Webots, Digital Twin 환경은 안전하고 대규모 학습을 가능하게 한다. 로봇은 수백만 번의 시뮬레이션 경험을 통해 제어 정책을 학습할 수 있으며, 이후 실제 로봇으로 이전할 수 있다.

Sim-to-Real 전이는 학습 기반 제어의 중요한 연구 분야이다. 시뮬레이션과 현실은 완전히 동일하지 않기 때문에 학습된 정책이 실제 환경에서 제대로 동작하지 않을 수 있다. 이를 현실 격차(Reality Gap)라고 한다. Domain Randomization, System Identification, Robust Training과 같은 기법은 이 문제를 해결하기 위해 사용된다.

모델 기반 강화학습(Model-Based Reinforcement Learning)은 환경 모델을 학습하여 미래를 예측하는 접근법이다. 단순한 시행착오보다 학습 효율이 높으며, MPC와 유사하게 미래 상태 예측을 활용한다.

인간-로봇 상호작용(HRI)에서도 학습 기반 제어는 중요한 역할을 한다. 로봇은 사용자의 선호도와 행동 패턴을 학습하여 보다 자연스럽고 개인화된 서비스를 제공할 수 있다. 협동 로봇, 서비스 로봇, 재활 로봇 분야에서 활용도가 높아지고 있다.

로봇 조작(Manipulation) 역시 학습 기반 제어의 주요 응용 분야이다. 물체를 잡고 이동하며 조립하는 과정은 접촉이 많고 모델링이 어렵다. 학습 기반 제어는 경험을 통해 다양한 물체와 상황에 적응할 수 있다.

자율주행차에서는 인지 기반 주행 정책, 행동 계획, 궤적 생성 등에 활용된다. 아직 안전 문제 때문에 핵심 제어는 모델 기반 방법이 주도하고 있지만, 학습 기반 기법은 점점 더 중요한 역할을 담당하고 있다.

안전성은 학습 기반 제어의 가장 큰 과제이다. 전통적인 제어기는 수학적 분석이 가능하지만, 학습된 정책은 예기치 않은 상황에서 예측하기 어려운 행동을 할 수 있다. 따라서 안전 강화학습, 제약조건 기반 최적화, 형식 검증, 불확실성 추정과 같은 기술이 활발히 연구되고 있다.

최근에는 하이브리드 제어 구조가 주목받고 있다. 전통적인 제어기가 안정성과 안전성을 보장하고, 학습 기반 제어기가 적응성과 성능 향상을 제공하는 방식이다. 이는 두 접근법의 장점을 결합한 현실적인 해결책으로 평가받고 있다.

파운데이션 모델과 Embodied AI의 발전은 학습 기반 제어의 새로운 가능성을 열고 있다. 대규모 로봇 데이터셋과 Vision-Language-Action 모델을 활용하여 로봇이 다양한 기술을 사전 학습한 뒤 새로운 작업에 빠르게 적응할 수 있는 시대가 열리고 있다.

Embodied Intelligence 관점에서 학습 기반 제어는 "설계된 행동"에서 "학습된 행동"으로의 전환을 의미한다. 과거에는 엔지니어가 모든 행동을 정의했지만, 이제는 로봇이 스스로 경험을 통해 행동을 획득할 수 있다. 이는 로봇이 지속적으로 성장하고 새로운 환경에 적응하며 미지의 상황에서도 동작할 수 있도록 만드는 핵심 능력이다. 따라서 학습 기반 제어는 인공지능과 로봇 제어를 연결하는 가장 중요한 기술 중 하나로 자리매김하고 있으며, 미래의 Embodied AI 시스템에서 핵심 역할을 수행하게 될 것이다.

##  

## 11.05 Safe Control Systems

![](images/image6.png){width="7.268055555555556in" height="7.268055555555556in"}

Safe Control Systems represent one of the most critical areas of modern robotics, autonomous systems, industrial automation, aerospace engineering, and intelligent transportation. As robots increasingly operate in close proximity to humans and perform tasks in complex, dynamic, and unpredictable environments, ensuring safety becomes just as important as achieving performance. A robot that performs a task efficiently but cannot guarantee safe behavior is unsuitable for real-world deployment. Consequently, safe control systems aim to ensure that robotic systems remain stable, predictable, reliable, and secure even when facing disturbances, failures, uncertainties, or unexpected environmental conditions.

The fundamental objective of a safe control system is not only to achieve desired performance but also to guarantee that the system remains within acceptable operational boundaries. Traditional control systems primarily focus on objectives such as trajectory tracking, speed regulation, force control, or energy efficiency. Safe control systems extend these goals by incorporating explicit safety requirements into the control architecture. These requirements may include collision avoidance, stability preservation, actuator protection, human safety, operational constraints, fault tolerance, cybersecurity resilience, and regulatory compliance.

Safety in robotics is fundamentally connected to risk management. Every robotic system interacts with a physical environment where actions can have real-world consequences. An industrial robot may collide with a worker, a drone may lose stability and crash, an autonomous vehicle may make an unsafe maneuver, or a medical robot may perform an incorrect action. Safe control systems seek to minimize the probability and severity of such events through careful design, monitoring, prediction, and intervention mechanisms.

One of the foundational concepts in safe control is constraint enforcement. Every physical system operates within a set of constraints that define safe operating conditions. Motors have torque limits, batteries have voltage limitations, mechanical structures have stress tolerances, and robots must avoid entering restricted areas. Safe controllers continuously monitor these constraints and ensure that control actions remain within allowable boundaries. Unlike conventional controllers that may prioritize performance alone, safe controllers explicitly account for operational limitations.

Feedback control plays a central role in safety. By continuously monitoring system states and environmental conditions, feedback controllers can detect deviations from desired behavior and apply corrective actions before dangerous situations develop. Closed-loop monitoring enables robots to adapt to disturbances, compensate for uncertainties, and maintain stability even when unexpected events occur. The reliability of this feedback process is one of the primary reasons modern autonomous systems can operate safely in dynamic environments.

Stability is one of the most important safety properties of any control system. An unstable system can exhibit uncontrollable behavior that may result in equipment damage, mission failure, or human injury. Safe control architectures place strong emphasis on stability analysis and verification. Techniques such as Lyapunov stability theory, robust control design, adaptive control, and nonlinear stability analysis are commonly employed to ensure that robotic systems remain stable under varying operating conditions.

Fault tolerance is another key component of safe control systems. Real-world systems inevitably experience hardware failures, sensor degradation, communication disruptions, software bugs, and unexpected environmental disturbances. A fault-tolerant control system is designed to continue operating safely even when parts of the system malfunction. Redundant sensors, backup controllers, fail-safe mechanisms, and fault diagnosis systems enable robots to detect failures and respond appropriately before catastrophic consequences occur.

Fault detection and isolation techniques are particularly important in safety-critical systems. These methods continuously monitor sensor measurements, actuator outputs, and internal system states to identify abnormal behavior. Once a fault is detected, the control system can isolate the affected component and initiate corrective actions. In autonomous vehicles, for example, fault detection systems monitor steering, braking, perception sensors, and computing platforms to ensure continued safe operation.

Emergency handling mechanisms provide an additional layer of protection. Even highly advanced control systems cannot anticipate every possible situation. Emergency stop systems, safety shutdown procedures, protective braking strategies, and safe-state transitions allow robots to enter predefined safe conditions when critical failures occur. These mechanisms are especially important in industrial automation, collaborative robotics, autonomous vehicles, and aerospace systems.

Human safety is one of the primary motivations behind safe control research. As robots increasingly share workspaces with humans, ensuring safe human-robot interaction becomes essential. Collaborative robots, service robots, healthcare robots, and autonomous delivery systems must operate in ways that minimize risks to nearby individuals. Safe control systems incorporate collision detection, force limitation, compliance control, speed regulation, and human-aware motion planning to maintain safe interactions.

Force control and compliance control are widely used in collaborative robotics. Traditional industrial robots were often isolated from humans behind protective barriers. Modern collaborative robots must physically interact with people while remaining safe. Compliance control allows robots to behave more flexibly when external forces are encountered. Instead of resisting unexpected contact, compliant robots can absorb impacts and reduce injury risks. This capability significantly enhances safety in shared environments.

Control Barrier Functions (CBFs) have emerged as a powerful mathematical framework for safety-critical control. A Control Barrier Function defines a safe region within the system state space and guarantees that the system remains within that region over time. By modifying control actions when safety boundaries are approached, CBFs provide formal safety guarantees while allowing robots to continue pursuing performance objectives. This approach has gained considerable attention in autonomous vehicles, robotics, and advanced control research.

Safe control systems often integrate predictive methods to anticipate future risks. Model Predictive Control is particularly attractive because it explicitly considers future system behavior and operational constraints. Rather than reacting after hazards occur, predictive controllers can anticipate unsafe conditions and take preventive actions. For example, an autonomous vehicle can reduce speed before reaching a dangerous situation, while a mobile robot can alter its trajectory to avoid future collisions.

Robust control contributes significantly to safety by addressing uncertainty. Real-world environments rarely match idealized models exactly. Sensor noise, parameter variations, changing payloads, weather conditions, and unknown disturbances all introduce uncertainty into system behavior. Robust control techniques ensure that acceptable performance and stability are maintained despite these uncertainties. This capability is particularly important for autonomous robots operating in unstructured environments.

The rise of Learning-Based Control and Artificial Intelligence has introduced new safety challenges. Machine learning systems often function as black boxes, making their behavior difficult to predict and verify. A reinforcement learning controller may discover highly effective strategies during training but behave unpredictably in unfamiliar situations. Consequently, safe AI and safe learning have become active areas of research. Techniques such as safe reinforcement learning, constrained optimization, uncertainty estimation, formal verification, and safety shielding seek to combine the adaptability of learning with the reliability of traditional control.

Verification and validation play essential roles in safe control system development. Before deployment, control systems must undergo extensive testing to ensure they satisfy safety requirements. Simulation platforms such as Isaac Sim, Gazebo, CARLA, Webots, and digital twin environments enable engineers to evaluate safety performance under diverse scenarios. Hardware-in-the-loop testing, formal verification, stress testing, and fault injection further improve confidence in system reliability.

Cybersecurity is becoming increasingly important within safe control architectures. Modern robots and autonomous systems are highly connected, relying on networks, cloud services, and distributed computing platforms. Cyberattacks targeting sensors, communication channels, or control software can compromise safety. Secure control systems therefore incorporate authentication, encryption, intrusion detection, secure communication protocols, and resilient control architectures to protect against malicious threats.

Functional safety standards provide structured frameworks for safety engineering. Standards such as ISO 26262 for automotive systems, IEC 61508 for industrial automation, ISO 10218 for industrial robots, and ISO 13849 for machine safety define methodologies for hazard analysis, risk assessment, verification, and system certification. Compliance with these standards is often required before commercial deployment.

In autonomous vehicles, safe control systems coordinate perception, prediction, planning, and execution while maintaining strict safety guarantees. In drones, safe control ensures stable flight under disturbances and system failures. In medical robotics, safe control protects patients and healthcare professionals. In industrial automation, safe control prevents accidents while maximizing productivity. Across all domains, safety serves as the foundation upon which autonomy is built.

From the perspective of embodied intelligence, safe control systems represent the mechanism that allows intelligent agents to interact responsibly with the physical world. Intelligence without safety can create unacceptable risks, while safety without intelligence limits autonomy and adaptability. Future robotic systems will increasingly integrate control theory, optimization, machine learning, world models, formal verification, and safety engineering into unified architectures capable of achieving both high performance and strong safety guarantees.

As robots become more autonomous and deeply integrated into society, the importance of safe control systems will continue to grow. The future of robotics depends not only on making machines more intelligent but also on ensuring that they remain trustworthy, predictable, transparent, and safe. Safe control systems therefore form one of the most essential foundations for the next generation of autonomous and embodied AI technologies.

---

# 11_05 안전 제어 시스템 (Safe Control Systems)

## 한글 버전

안전 제어 시스템(Safe Control Systems)은 현대 로봇공학, 자율 시스템, 산업 자동화, 항공우주 공학, 지능형 교통 시스템에서 가장 중요한 연구 분야 중 하나이다. 로봇이 인간과 가까운 공간에서 활동하고 복잡하며 예측하기 어려운 환경에서 임무를 수행하게 되면서 성능만큼이나 안전성이 중요해졌다. 아무리 뛰어난 성능을 가진 로봇이라도 안전을 보장할 수 없다면 실제 환경에서 사용할 수 없다. 따라서 안전 제어 시스템의 목표는 외란, 고장, 불확실성, 예기치 못한 상황이 발생하더라도 시스템이 안정적이고 예측 가능하며 신뢰성 있게 동작하도록 만드는 것이다.

안전 제어 시스템의 가장 기본적인 목적은 원하는 성능을 달성하는 것뿐만 아니라 시스템이 항상 허용된 운영 범위 내에서 동작하도록 보장하는 것이다. 전통적인 제어 시스템은 궤적 추종, 속도 제어, 힘 제어, 에너지 효율과 같은 목표에 집중한다. 반면 안전 제어 시스템은 충돌 방지, 안정성 유지, 구동기 보호, 인간 안전, 운영 제약조건 준수, 고장 허용, 사이버 보안, 규제 준수와 같은 안전 요구사항을 제어 구조에 통합한다.

로봇 안전은 본질적으로 위험 관리(Risk Management)와 연결된다. 로봇은 물리적 세계와 상호작용하기 때문에 모든 행동은 실제 결과를 초래할 수 있다. 산업용 로봇은 작업자와 충돌할 수 있고, 드론은 추락할 수 있으며, 자율주행차는 위험한 조향을 수행할 수 있다. 의료 로봇은 잘못된 동작으로 환자에게 위해를 줄 수 있다. 안전 제어 시스템은 이러한 사고의 발생 가능성과 피해 규모를 최소화하는 것을 목표로 한다.

안전 제어의 핵심 개념 중 하나는 제약조건 관리(Constraint Enforcement)이다. 모든 물리 시스템은 안전한 동작 범위를 정의하는 다양한 제약을 가진다. 모터의 토크 한계, 배터리 전압 제한, 기계 구조물의 응력 한계, 금지 구역 진입 제한 등이 대표적인 예이다. 안전 제어기는 이러한 제약을 지속적으로 감시하며 제어 입력이 허용 범위를 벗어나지 않도록 보장한다.

피드백 제어는 안전 확보의 핵심 메커니즘이다. 시스템 상태와 환경 정보를 지속적으로 관찰함으로써 이상 징후를 조기에 감지하고 위험 상황이 발생하기 전에 보정 동작을 수행할 수 있다. 이러한 폐루프 구조 덕분에 로봇은 외란과 불확실성 속에서도 안정성을 유지할 수 있다.

안정성(Stability)은 안전의 가장 중요한 요소 중 하나이다. 불안정한 시스템은 제어 불가능한 동작을 보일 수 있으며, 이는 장비 손상이나 인명 피해로 이어질 수 있다. 따라서 안전 제어 시스템은 Lyapunov 안정성 이론, 강인 제어, 적응 제어, 비선형 안정성 분석 등을 활용하여 다양한 조건에서 안정성을 검증한다.

고장 허용(Fault Tolerance)은 안전 제어 시스템의 또 다른 핵심 요소이다. 실제 환경에서는 센서 고장, 통신 장애, 하드웨어 손상, 소프트웨어 오류가 언제든지 발생할 수 있다. 고장 허용 제어 시스템은 일부 구성 요소가 고장 나더라도 안전하게 동작을 지속할 수 있도록 설계된다. 이를 위해 중복 센서, 백업 제어기, Fail-Safe 메커니즘, 고장 진단 시스템이 사용된다.

고장 감지 및 분리(Fault Detection and Isolation)는 안전 필수 시스템에서 매우 중요하다. 센서 데이터, 액추에이터 상태, 내부 변수 등을 지속적으로 모니터링하여 이상 동작을 탐지하고 문제가 발생한 구성 요소를 식별한다. 예를 들어 자율주행차는 조향 시스템, 제동 시스템, 센서, 컴퓨팅 장치의 상태를 지속적으로 감시한다.

비상 대응 메커니즘(Emergency Handling)은 최후의 안전 장치 역할을 한다. 비상 정지(E-Stop), 안전 정지, 보호 제동, 안전 상태 전환과 같은 기능은 치명적인 상황에서 시스템을 즉시 안전한 상태로 이동시킨다. 이는 산업용 로봇, 협동 로봇, 드론, 자율주행차에서 필수적인 기능이다.

인간 안전(Human Safety)은 안전 제어 연구의 가장 중요한 목적 중 하나이다. 협동 로봇, 서비스 로봇, 의료 로봇, 배송 로봇은 인간과 동일한 공간에서 활동하기 때문에 안전한 인간-로봇 상호작용이 필수적이다. 이를 위해 충돌 감지, 힘 제한, 속도 제한, 인간 인식 기반 제어 등이 사용된다.

힘 제어와 순응 제어(Compliance Control)는 협동 로봇에서 널리 사용된다. 과거 산업용 로봇은 안전 펜스 뒤에서 동작했지만, 현대 협동 로봇은 사람과 직접 상호작용해야 한다. 순응 제어는 외부 힘이 가해졌을 때 부드럽게 반응하도록 하여 충격을 줄이고 부상 위험을 감소시킨다.

최근에는 Control Barrier Function(CBF)이 안전 필수 제어를 위한 강력한 수학적 도구로 주목받고 있다. CBF는 시스템 상태 공간에서 안전 영역을 정의하고, 제어 입력을 수정하여 시스템이 항상 안전 영역 안에 머물도록 보장한다. 이를 통해 성능과 안전성을 동시에 확보할 수 있다.

예측 기반 제어 역시 안전 향상에 중요한 역할을 한다. 특히 MPC는 미래 상태를 예측하고 제약조건을 고려하기 때문에 위험 상황이 발생하기 전에 예방 조치를 취할 수 있다. 자율주행차는 위험 구간에 진입하기 전에 감속할 수 있고, 이동 로봇은 미래 충돌 가능성을 고려하여 경로를 수정할 수 있다.

강인 제어(Robust Control)는 불확실성을 다루기 위한 중요한 기술이다. 센서 노이즈, 환경 변화, 하중 변화, 날씨 변화와 같은 요소가 존재하더라도 시스템이 안정성과 성능을 유지하도록 설계된다.

AI와 학습 기반 제어의 발전은 새로운 안전 문제를 제기하고 있다. 머신러닝 모델은 종종 블랙박스 특성을 가지기 때문에 동작을 예측하고 검증하기 어렵다. 따라서 Safe Reinforcement Learning, 안전 차폐(Safety Shielding), 형식 검증(Formal Verification), 불확실성 추정 등이 활발히 연구되고 있다.

검증과 검증(Verification & Validation)은 안전 제어 개발 과정에서 필수적이다. Isaac Sim, Gazebo, CARLA, Webots, Digital Twin 환경은 다양한 시나리오에서 안전성을 평가할 수 있도록 지원한다. Hardware-in-the-Loop 시험과 Fault Injection 테스트도 널리 사용된다.

사이버 보안은 현대 안전 제어 시스템에서 점점 더 중요해지고 있다. 네트워크 연결이 증가하면서 해킹과 악의적 공격이 안전 문제로 이어질 수 있기 때문이다. 따라서 암호화, 인증, 침입 탐지, 안전 통신 프로토콜이 안전 구조에 포함된다.

또한 ISO 26262, IEC 61508, ISO 10218, ISO 13849와 같은 기능 안전 표준은 위험 분석, 검증, 인증 절차를 정의하여 상용화 이전에 안전성을 보장하도록 한다.

Embodied Intelligence 관점에서 안전 제어 시스템은 지능형 에이전트가 물리 세계와 책임감 있게 상호작용하도록 만드는 핵심 메커니즘이다. 안전이 없는 지능은 위험을 초래할 수 있으며, 지능이 없는 안전은 자율성과 효율성을 제한한다. 미래의 로봇은 제어 이론, 최적화, AI, 월드 모델, 형식 검증, 안전 공학을 통합한 형태로 발전할 것이다.

결국 미래 로봇의 성공은 단순히 더 똑똑한 기계를 만드는 것이 아니라, 인간이 신뢰할 수 있는 안전한 기계를 만드는 데 달려 있다. 따라서 안전 제어 시스템은 차세대 자율 로봇과 Embodied AI의 가장 중요한 기반 기술 중 하나로 계속 발전하게 될 것이다.
