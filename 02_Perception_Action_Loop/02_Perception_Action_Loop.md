**Volume 04. Embodied AI and Robotics**


# Chapter 02. Perception Action Loop

![](images/image1.png){width="7.268055555555556in" height="7.268055555555556in"}

The Perception-Action Loop is one of the most fundamental concepts in Embodied AI and Robotics. It describes the continuous cycle through which a robot observes its environment, interprets sensory information, makes decisions, executes actions, and then perceives the consequences of those actions. Unlike traditional software systems that process static inputs and generate outputs independently, embodied agents exist within dynamic physical environments where perception and action are tightly coupled. This continuous interaction forms the basis of intelligent behavior. The structure of this chapter is defined within the Embodied AI and Robotics volume as a foundational bridge between sensing, cognition, learning, and physical control.

The chapter begins with Perception-Action Foundations, which introduce the theoretical principles underlying sensorimotor intelligence. Here, intelligence is viewed not as isolated computation but as an ongoing interaction between an agent and its environment. Perception provides information about the world, while action changes the world, creating new sensory experiences that drive future decisions.

The next section, Sensing and State Estimation, focuses on how robots acquire information from cameras, LiDAR, IMUs, force sensors, GNSS receivers, and other sensing modalities. Raw sensor measurements are often incomplete, noisy, and uncertain. State estimation techniques such as Kalman Filters, Particle Filters, and Bayesian estimation are used to construct reliable representations of the robot's position, velocity, orientation, and environmental context. State estimation serves as the robot's internal understanding of reality.

Action Selection addresses how a robot chooses what to do based on its current state and objectives. This includes rule-based decision systems, planning algorithms, optimization approaches, and reinforcement learning policies. Action selection transforms perception into purposeful behavior by identifying the most appropriate response to current environmental conditions.

Feedback Control Loops examine how actions are executed reliably in the real world. Control systems continuously compare desired states with actual states and generate corrective commands. Classical PID controllers, modern Model Predictive Control (MPC), adaptive control, and learning-based control methods all operate within feedback loops that maintain stability and accuracy despite disturbances and uncertainties.

Closed-Loop Learning extends the perception-action framework into learning systems. Rather than relying solely on pre-programmed behavior, robots continuously improve through interaction with the environment. Reinforcement learning, online adaptation, self-supervised learning, and lifelong learning all depend on repeated cycles of perception, action, feedback, and policy updates. Learning emerges directly from experience.

Finally, Real-Time Robot Behavior focuses on integrating perception, decision-making, and control into operational robotic systems. Real-world robots must function under strict timing constraints while interacting with unpredictable environments. Real-time behavior requires low-latency sensing, fast decision-making, reliable control execution, and robust system architectures capable of operating continuously in changing conditions.

Taken together, the Perception-Action Loop represents the fundamental operating principle of embodied intelligence. Every autonomous robot, from industrial manipulators and warehouse AMRs to autonomous vehicles and humanoid robots, depends on this cycle to interact effectively with the physical world. The loop transforms sensing into understanding, understanding into action, and action into learning, creating a self-sustaining process that enables adaptive and intelligent behavior.

---

## How 02_Perception_Action_Loop Connects to the Entire Structure

Within the overall architecture of the Universe of AI, the Perception-Action Loop serves as one of the most important connecting mechanisms between intelligence and physical embodiment. It is the operational process that transforms abstract AI capabilities into real-world behavior. While earlier volumes establish the foundations of learning, reasoning, representation, and generative intelligence, this chapter explains how those capabilities become actionable within physical systems.

The chapter is directly connected to Volume 01: AI Foundations. Concepts such as intelligence, reasoning, knowledge representation, probabilistic inference, optimization, and reinforcement learning provide the theoretical foundations for perception and action. The Perception-Action Loop can be viewed as the physical realization of the intelligence concepts introduced throughout the foundational AI chapters.

It is also strongly connected to Volume 02: Modern Deep Learning. Robot perception relies heavily on deep neural networks, representation learning, self-supervised learning, multimodal learning, and reinforcement learning. State estimation and action policies increasingly utilize deep learning models that transform high-dimensional sensor data into meaningful representations. The closed-loop learning mechanisms discussed in this chapter are direct applications of machine learning principles operating in dynamic environments.

Connections to Volume 03: LLM and Generative AI are becoming increasingly important. Modern embodied agents combine language understanding, planning, memory, and reasoning with physical interaction. Agentic AI, tool use, multimodal reasoning, world models, and memory systems all contribute to higher-level decision-making within the perception-action cycle. Future robots will increasingly rely on Vision-Language-Action models that integrate perception and action through foundation-model architectures.

Within Volume 04 itself, this chapter acts as a central hub connecting nearly every subsequent topic. Robot Perception, Computer Vision, Object Detection, Tracking, Segmentation, and 3D Vision all provide the sensing capabilities required for perception. SLAM and Mapping provide spatial understanding and localization. Path Planning and Robot Control convert decisions into executable actions. Reinforcement Learning and World Models provide adaptive decision-making and predictive reasoning. Digital Twins support simulation-based learning, while Real-World Deployment validates the complete perception-action cycle in operational environments.

The Perception-Action Loop is equally important for specialized robotic domains. Humanoid robots rely on it for balance, locomotion, manipulation, and interaction. Industrial robots use it for precision control and automation. Autonomous vehicles employ perception-action cycles for driving decisions and motion control. UAVs depend on it for autonomous flight and navigation. Multi-agent robotic systems extend the loop across multiple interacting agents, creating collective intelligence.

The chapter also forms a bridge toward Volume 05: AGI and ASI. Many theories of AGI suggest that intelligence emerges through continuous interaction with environments rather than passive information processing alone. Concepts such as world models, autonomous agents, memory systems, causal reasoning, self-improvement, and embodied cognition all depend on perception-action cycles operating over extended time horizons.

Finally, the Perception-Action Loop depends heavily on the infrastructure discussed in Volume 06: AI Systems and Infrastructure. Real-time perception, low-latency inference, edge computing, distributed AI systems, accelerators, and scalable deployment architectures are necessary to support continuous sensing, decision-making, and control. Without robust infrastructure, real-world perception-action systems cannot operate effectively.

For this reason, the Perception-Action Loop can be viewed as the central nervous system of Embodied AI. It links sensing to cognition, cognition to action, action to learning, and learning to intelligence. Nearly every topic throughout the AI, Robotics, AGI, and Infrastructure volumes either contributes to or depends upon this continuous cycle. As a result, understanding the Perception-Action Loop is essential for understanding how artificial intelligence ultimately becomes physical intelligence capable of operating autonomously in the real world.

## 02_Perception_Action_Loop 개요

Perception-Action Loop(인지-행동 루프)는 Embodied AI와 Robotics 분야에서 가장 근본적인 개념 중 하나이다. 이는 로봇이 주변 환경을 관찰하고, 감지된 정보를 해석하며, 행동을 결정하고, 실제 행동을 수행한 뒤, 그 결과를 다시 인식하는 순환 과정을 의미한다. 전통적인 소프트웨어 시스템이 입력을 받아 출력을 생성하는 구조라면, 체화된(embodied) 지능 시스템은 물리적 환경 속에서 지속적으로 상호작용하며 동작한다. 따라서 인지와 행동은 분리된 기능이 아니라 하나의 연속적인 과정으로 연결된다. 이 장은 Embodied AI and Robotics 구조 내에서 센싱, 학습, 의사결정, 제어를 연결하는 핵심적인 역할을 담당한다.

Perception-Action Foundations에서는 센서운동(sensorimotor) 지능의 기본 원리를 다룬다. 여기서 지능은 단순한 계산 능력이 아니라 에이전트와 환경 사이의 지속적인 상호작용 과정으로 이해된다. 인지는 환경에 대한 정보를 제공하고, 행동은 환경을 변화시키며, 그 결과로 새로운 감각 정보가 생성된다. 이러한 순환이 지능적 행동의 출발점이 된다.

Sensing and State Estimation에서는 로봇이 카메라, LiDAR, IMU, 힘 센서, GNSS 등 다양한 센서를 통해 환경 정보를 수집하는 과정을 설명한다. 센서 데이터는 본질적으로 잡음과 불확실성을 포함하고 있기 때문에, 칼만 필터(Kalman Filter), 파티클 필터(Particle Filter), 베이지안 추정(Bayesian Estimation)과 같은 기법을 사용하여 로봇의 위치, 자세, 속도 및 주변 환경 상태를 추정한다. 상태 추정은 로봇이 세상을 이해하는 내부 모델을 형성하는 과정이다.

Action Selection에서는 현재 상태와 목표를 바탕으로 어떤 행동을 수행할지를 결정하는 과정을 다룬다. 규칙 기반 시스템, 경로 계획 알고리즘, 최적화 기법, 강화학습 정책 등이 여기에 포함된다. 행동 선택은 단순한 인지를 실제 목적 지향적 행동으로 전환하는 핵심 단계이다.

Feedback Control Loops에서는 결정된 행동을 현실 세계에서 안정적으로 수행하기 위한 제어 구조를 설명한다. 제어 시스템은 목표 상태와 실제 상태를 지속적으로 비교하여 오차를 줄이는 방향으로 제어 명령을 생성한다. PID 제어기, MPC(Model Predictive Control), 적응 제어, 학습 기반 제어 등은 모두 이러한 피드백 루프 안에서 동작한다.

Closed-Loop Learning에서는 인지-행동 루프를 학습 시스템으로 확장한다. 로봇은 단순히 사전에 프로그래밍된 행동을 반복하는 것이 아니라 환경과의 상호작용을 통해 지속적으로 성능을 향상시킨다. 강화학습, 온라인 학습, 자기지도학습(Self-Supervised Learning), 평생학습(Lifelong Learning)은 모두 인지, 행동, 피드백, 정책 업데이트의 반복 과정을 기반으로 한다.

Real-Time Robot Behavior에서는 이러한 모든 요소를 실제 로봇 시스템에 통합하는 방법을 다룬다. 현실 세계의 로봇은 예측 불가능한 환경 속에서 제한된 시간 내에 센싱, 판단, 제어를 수행해야 한다. 따라서 저지연 센싱, 빠른 의사결정, 안정적인 제어, 견고한 시스템 아키텍처가 필수적이다.

결국 Perception-Action Loop는 체화 지능이 작동하는 가장 기본적인 원리이다. 산업용 로봇, 물류 AMR, 자율주행차, 드론, 휴머노이드에 이르기까지 모든 자율 시스템은 이 순환 구조를 기반으로 환경과 상호작용한다. 이 루프는 센싱을 이해로, 이해를 행동으로, 행동을 학습으로 연결하며 지속적으로 적응하고 발전하는 지능의 기반을 형성한다.

---

## 02_Perception_Action_Loop가 전체 구조와 연결되는 방식

Universe of AI 전체 구조에서 Perception-Action Loop는 인공지능과 물리적 세계를 연결하는 핵심 메커니즘이다. 이는 추상적인 AI 기술이 실제 세계의 행동으로 구현되는 과정을 설명한다. 앞선 볼륨들이 학습, 추론, 표현, 생성형 AI의 원리를 설명한다면, 이 장은 그러한 지능이 실제 로봇의 행동으로 어떻게 구현되는지를 다룬다.

Volume 01 AI Foundations와는 매우 밀접하게 연결된다. 지능, 추론, 지식표현, 확률적 추론, 최적화, 강화학습과 같은 개념들은 모두 인지와 행동의 이론적 기반을 제공한다. Perception-Action Loop는 이러한 지능 이론이 물리적 환경에서 구현되는 형태라고 볼 수 있다.

Volume 02 Modern Deep Learning과의 연계성도 매우 크다. 로봇의 인지는 심층신경망, 표현학습, 자기지도학습, 멀티모달 학습, 강화학습 등에 의존한다. 상태 추정과 행동 정책 역시 딥러닝 모델을 활용하여 고차원 센서 데이터를 의미 있는 정보로 변환한다. 이 장에서 다루는 폐루프 학습은 머신러닝이 실제 환경에서 동작하는 대표적인 사례이다.

Volume 03 LLM and Generative AI와의 연결도 점점 중요해지고 있다. 최신 로봇은 언어 이해, 계획, 기억, 추론 기능을 물리적 행동과 결합한다. Agentic AI, Tool Use, Memory Systems, World Models, Multimodal Reasoning은 모두 Perception-Action Loop 안에서 고수준 의사결정을 담당한다. 미래의 로봇은 Vision-Language-Action(VLA) 모델을 중심으로 인지와 행동을 통합하게 될 것이다.

Volume 04 Embodied AI and Robotics 내부에서는 이 장이 사실상 중심 허브 역할을 한다. Robot Perception, Computer Vision, Object Detection, Tracking, Segmentation, 3D Vision은 모두 인지 기능을 제공한다. SLAM과 Mapping은 위치와 환경 이해를 담당한다. Path Planning과 Robot Control은 행동 실행을 담당한다. Reinforcement Learning과 World Models은 적응적 의사결정과 미래 예측을 가능하게 한다. Digital Twin은 시뮬레이션 기반 학습을 지원하며, Real-World Deployment는 실제 환경에서의 검증을 담당한다.

또한 Humanoid Robots, Industrial Robotics, Autonomous Vehicles, Drones, Multi-Agent Robotics와 같은 전문 분야도 모두 Perception-Action Loop를 기반으로 한다. 휴머노이드는 보행과 균형, 조작을 위해 이 루프를 사용하며, 자율주행차는 주행 의사결정과 제어를 위해 활용한다. 드론은 비행 안정화와 자율비행을 위해, 다중 로봇 시스템은 협업과 집단지능을 위해 이를 확장하여 사용한다.

Volume 05 AGI and ASI와도 깊은 관련이 있다. 많은 AGI 연구자들은 지능이 단순한 정보 처리에서 나오는 것이 아니라 환경과의 지속적인 상호작용에서 발생한다고 본다. World Models, Autonomous Agents, Memory Systems, Causal Reasoning, Self-Improvement와 같은 AGI 핵심 요소들은 모두 장기적인 Perception-Action Loop 위에서 동작한다.

Volume 06 AI Systems and Infrastructure는 이러한 루프를 실제로 구현하기 위한 기반을 제공한다. 실시간 추론, 엣지 컴퓨팅, GPU 가속, 분산 시스템, 저지연 통신 인프라는 인지-행동 루프가 끊김 없이 작동하도록 지원한다. 강력한 AI 인프라가 없다면 실제 환경에서 안정적인 Perception-Action 시스템을 구축할 수 없다.

결론적으로 Perception-Action Loop는 Embodied AI의 신경계와 같은 역할을 수행한다. 이는 센싱을 인지로 연결하고, 인지를 의사결정으로 연결하며, 의사결정을 행동으로 연결하고, 행동의 결과를 다시 학습으로 연결한다. 따라서 Universe of AI 전체 구조에서 이 장은 AI, 로보틱스, AGI, 그리고 인프라를 하나의 통합된 지능 시스템으로 묶어주는 핵심 연결 고리라고 할 수 있다.

##  

## 02.00 Perception Action Foundations

![](images/image2.png){width="7.268055555555556in" height="7.268055555555556in"}

Perception-Action Foundations form the conceptual and operational basis of embodied intelligence. In biological organisms, intelligence does not emerge solely from internal reasoning or abstract computation. Instead, it develops through continuous interaction between an agent and its environment. Animals, humans, and intelligent machines learn about the world by perceiving environmental conditions, performing actions, observing the consequences of those actions, and adapting future behavior accordingly. This continuous cycle of sensing, acting, and learning is known as the Perception-Action Loop, and it represents one of the most fundamental principles underlying robotics, autonomous systems, and Embodied AI. The position of this chapter within the Embodied AI and Robotics structure reflects its foundational role in connecting perception, decision-making, control, learning, and physical interaction.

Traditional artificial intelligence systems were largely designed as disembodied computational systems. They received predefined inputs, processed information internally, and produced outputs without directly interacting with the physical world. While such systems achieved remarkable success in areas such as game playing, classification, search, and language processing, they lacked the ability to experience and manipulate their environments. Embodied intelligence introduces a different perspective. Intelligence is viewed not merely as information processing but as an emergent property arising from continuous interaction with the surrounding world. Knowledge is grounded in physical experience, and cognition is inseparable from perception and action.

The perception-action paradigm begins with sensing. An intelligent agent continuously observes its environment through sensors that capture information about the external world and the agent\'s internal state. Biological systems rely on vision, hearing, touch, smell, and proprioception. Robotic systems employ cameras, LiDAR sensors, radar, microphones, inertial measurement units, force sensors, and numerous other sensing modalities. These sensors provide raw observations that serve as the foundation for all subsequent cognitive processes.

Perception transforms raw sensory signals into meaningful representations of reality. The agent must identify objects, estimate positions, recognize events, understand spatial relationships, and infer environmental dynamics. Perception is therefore more than simple sensing; it is the process of constructing an internal model of the world. Modern perception systems increasingly rely on deep learning, probabilistic inference, sensor fusion, and multimodal reasoning to generate robust and reliable interpretations of complex environments.

Once a representation of the environment has been established, the agent must determine how to respond. This stage involves decision-making and action selection. Actions may range from simple motor commands to sophisticated plans involving long-term objectives. A robot navigating through a warehouse, an autonomous vehicle negotiating traffic, or a humanoid robot manipulating objects must continuously evaluate its goals, constraints, and environmental conditions before selecting appropriate actions.

The execution of actions changes the environment. Every movement, manipulation, communication, or navigation command modifies the state of the world. These environmental changes create new sensory inputs, which are again perceived and interpreted by the agent. This continuous cycle forms a closed-loop system in which perception influences action and action influences future perception. Unlike open-loop systems that operate without feedback, intelligent embodied systems depend fundamentally on this circular interaction.

Feedback is a critical component of the perception-action framework. Because real-world environments are uncertain, dynamic, and often unpredictable, actions rarely produce exactly the expected outcomes. Feedback mechanisms allow the agent to compare intended results with actual results and make corrective adjustments. This principle forms the basis of control theory, adaptive behavior, and autonomous operation. Without feedback, intelligent behavior would rapidly degrade in the presence of disturbances and uncertainty.

Learning emerges naturally from repeated perception-action cycles. As agents interact with their environments, they accumulate experiences that can be used to improve future behavior. Reinforcement learning formalizes this process by associating actions with rewards and penalties. Self-supervised learning extracts structure from sensory experiences without requiring explicit labels. Lifelong learning extends adaptation across long time horizons, enabling agents to continually refine their models and policies throughout their operational lifetime.

The perception-action loop also provides the foundation for world models. By repeatedly observing how actions affect future observations, agents can learn predictive models of environmental dynamics. These models allow simulation, planning, reasoning, and anticipation of future events before actions are physically executed. The development of accurate world models is increasingly viewed as a critical step toward advanced embodied intelligence and eventually Embodied AGI.

From an engineering perspective, perception-action systems must operate under strict real-time constraints. Sensors generate data continuously, decisions must be made rapidly, and actions must be executed reliably. Delays, inaccuracies, or failures at any stage of the loop can degrade overall system performance. Consequently, robotics architectures are designed around tightly integrated sensing, computation, planning, and control pipelines that enable continuous operation in dynamic environments.

The importance of perception-action foundations extends far beyond robotics. Autonomous vehicles, drones, industrial robots, service robots, humanoid systems, and future general-purpose embodied agents all rely on this fundamental framework. Even biological intelligence can be interpreted through the lens of perception-action interactions. Understanding this loop therefore provides insight into both natural intelligence and artificial intelligence.

Ultimately, Perception-Action Foundations establish the central principle of embodied intelligence: intelligence is not simply something an agent possesses internally. Intelligence emerges through ongoing interaction with the environment. Perception creates understanding, understanding guides action, action transforms the environment, and environmental changes generate new experiences. Through this continuous cycle, intelligent systems become adaptive, autonomous, goal-directed, and capable of operating effectively in the real world.

---

# 02_00 인지-행동 기초 (Perception-Action Foundations)

## 한글 번역

Perception-Action Foundations는 체화 지능(Embodied Intelligence)의 개념적·운용적 기반을 형성한다. 생물학적 유기체에서 지능은 단순한 내부 추론이나 추상적 계산만으로 발생하지 않는다. 오히려 지능은 에이전트와 환경 사이의 지속적인 상호작용을 통해 형성된다. 동물, 인간, 그리고 지능형 기계는 환경을 인식하고, 행동을 수행하며, 그 결과를 관찰하고, 이를 바탕으로 미래의 행동을 수정하면서 세상을 학습한다. 이러한 감지(Sensing), 행동(Action), 학습(Learning)의 반복적인 순환 구조를 Perception-Action Loop라고 하며, 이는 로보틱스, 자율시스템, Embodied AI를 지탱하는 가장 근본적인 원리 중 하나이다. 이 장이 Embodied AI and Robotics 구조에서 초기에 위치하는 이유도 바로 인지, 의사결정, 제어, 학습, 물리적 상호작용을 연결하는 기초 역할을 수행하기 때문이다.

전통적인 인공지능 시스템은 대부분 비체화(disembodied)된 계산 시스템으로 설계되었다. 이러한 시스템은 입력을 받아 내부적으로 처리한 후 결과를 출력하지만 실제 물리적 세계와 직접 상호작용하지는 않는다. 게임 플레이, 분류, 검색, 자연어 처리와 같은 분야에서는 큰 성공을 거두었지만, 환경을 경험하고 변화시키는 능력은 제한적이었다. 반면 체화 지능은 지능을 단순한 정보처리가 아닌 환경과의 지속적인 상호작용 속에서 발생하는 현상으로 본다. 지식은 물리적 경험에 기반하며, 인지는 행동과 분리될 수 없는 과정으로 이해된다.

인지-행동 패러다임은 센싱에서 시작된다. 지능형 에이전트는 환경과 자신의 내부 상태를 다양한 센서를 통해 지속적으로 관찰한다. 생물학적 시스템은 시각, 청각, 촉각, 후각, 고유수용감각을 활용하며, 로봇은 카메라, LiDAR, 레이더, 마이크, IMU, 힘 센서 등 다양한 센서를 사용한다. 이러한 센서들은 원시 데이터를 제공하며 모든 인지 과정의 출발점이 된다.

Perception은 원시 센서 데이터를 의미 있는 현실 모델로 변환하는 과정이다. 에이전트는 물체를 인식하고, 위치를 추정하며, 사건을 감지하고, 공간적 관계를 이해하며, 환경의 변화를 추론해야 한다. 따라서 인지는 단순한 감지가 아니라 세계에 대한 내부 표현을 구축하는 과정이라고 할 수 있다. 현대의 인지 시스템은 딥러닝, 확률 추론, 센서 융합, 멀티모달 추론 기술을 활용하여 복잡한 환경을 안정적으로 이해한다.

환경에 대한 내부 표현이 형성되면 다음 단계는 행동 결정이다. 이 과정에서는 현재 상태와 목표를 고려하여 어떤 행동을 수행할지를 선택한다. 행동은 단순한 모터 명령일 수도 있고 장기 목표를 포함하는 복잡한 계획일 수도 있다. 창고를 이동하는 AMR, 교통 상황을 판단하는 자율주행차, 물체를 조작하는 휴머노이드 로봇 모두 끊임없이 목표와 환경을 평가하며 행동을 선택한다.

행동이 수행되면 환경은 변화한다. 이동, 조작, 통신, 작업 수행과 같은 모든 행동은 세계의 상태를 변경한다. 이러한 변화는 새로운 감각 정보를 생성하고, 에이전트는 다시 이를 인식한다. 이 과정이 반복되면서 폐루프(Closed Loop) 구조가 형성된다. 인지가 행동에 영향을 미치고, 행동은 다시 미래의 인지에 영향을 미친다. 피드백이 없는 개루프(Open Loop) 시스템과 달리, 체화 지능 시스템은 이러한 순환 구조에 의존한다.

피드백은 Perception-Action Framework의 핵심 요소이다. 실제 환경은 불확실하고 동적이며 예측하기 어렵다. 따라서 행동이 항상 의도한 결과를 정확히 만들어내는 것은 아니다. 피드백 메커니즘은 목표 결과와 실제 결과를 비교하여 오차를 수정하고 행동을 조정한다. 이러한 원리는 제어 이론, 적응 행동, 자율 시스템의 기반이 된다.

학습은 반복적인 인지-행동 과정 속에서 자연스럽게 발생한다. 에이전트는 환경과 상호작용하면서 경험을 축적하고 이를 활용하여 미래 행동을 개선한다. 강화학습은 행동과 보상을 연결하여 학습을 수행하며, 자기지도학습은 별도의 라벨 없이 경험으로부터 구조를 발견한다. 평생학습은 이러한 적응 과정을 장기간에 걸쳐 지속하여 시스템이 지속적으로 발전할 수 있도록 한다.

Perception-Action Loop는 또한 월드 모델(World Model)의 기초가 된다. 에이전트는 행동이 미래 관측에 어떤 영향을 미치는지 반복적으로 학습하면서 환경의 동적 모델을 구축한다. 이를 통해 실제 행동을 수행하기 전에 시뮬레이션, 계획, 추론, 미래 예측이 가능해진다. 최근에는 이러한 월드 모델이 Embodied AGI로 가는 핵심 기술로 평가받고 있다.

공학적 관점에서 인지-행동 시스템은 실시간으로 동작해야 한다. 센서는 지속적으로 데이터를 생성하고, 의사결정은 빠르게 이루어져야 하며, 행동은 신뢰성 있게 수행되어야 한다. 루프의 어느 한 부분이라도 지연되거나 실패하면 전체 시스템의 성능이 저하된다. 따라서 로봇 아키텍처는 센싱, 연산, 계획, 제어를 긴밀하게 통합하는 구조로 설계된다.

Perception-Action Foundations의 중요성은 로봇 분야를 넘어선다. 자율주행차, 드론, 산업용 로봇, 서비스 로봇, 휴머노이드, 미래의 범용 로봇 에이전트 모두 이 원리에 기반한다. 심지어 생물학적 지능 역시 인지와 행동의 반복적 상호작용이라는 관점에서 설명할 수 있다. 따라서 Perception-Action Loop를 이해하는 것은 자연 지능과 인공지능을 동시에 이해하는 핵심 열쇠가 된다.

결국 Perception-Action Foundations는 체화 지능의 가장 중요한 원칙을 제시한다. 지능은 단순히 내부에 존재하는 능력이 아니라 환경과의 지속적인 상호작용 속에서 나타나는 현상이다. 인지는 이해를 만들고, 이해는 행동을 이끌며, 행동은 환경을 변화시키고, 환경 변화는 새로운 경험을 만들어낸다. 이러한 순환 과정을 통해 지능형 시스템은 적응적이고 자율적이며 목표 지향적인 존재로 발전하게 된다.

##  

## 02.01 Sensing and State Estimation

![](images/image3.png){width="7.268055555555556in" height="7.268055555555556in"}

Sensing and State Estimation form the perceptual foundation of all intelligent robotic systems. Before a robot can make decisions, plan actions, or interact with the physical world, it must first understand its current condition and its surrounding environment. This understanding does not emerge directly from raw sensor measurements. Instead, it is constructed through a process that transforms noisy, incomplete, and uncertain observations into meaningful estimates of the robot's state and the state of the environment. Within the Perception-Action Loop, sensing provides the information entering the system, while state estimation converts that information into actionable knowledge. As a result, Sensing and State Estimation represent one of the most critical building blocks of Embodied AI and Robotics.

The physical world is inherently complex and uncertain. Sensors do not observe reality perfectly. Cameras may be affected by lighting conditions, shadows, reflections, or motion blur. LiDAR systems may suffer from occlusions, sparse measurements, or adverse weather conditions. GPS signals may experience multipath interference or temporary signal loss. IMU measurements accumulate drift over time. Microphones are influenced by environmental noise. Every sensing modality contains limitations, measurement errors, and uncertainty. Consequently, intelligent systems cannot rely solely on raw observations. They must continuously estimate what is most likely happening in the world despite incomplete information.

Sensing refers to the process by which a robot acquires information about itself and its environment through various sensors. These sensors serve as the robot's connection to the physical world. Visual sensors such as monocular cameras, stereo cameras, RGB-D cameras, and event cameras provide information about appearance, motion, depth, and scene structure. LiDAR sensors generate three-dimensional representations of surrounding environments through laser-based distance measurements. Radar systems offer robust sensing under challenging weather conditions. Ultrasonic sensors support short-range obstacle detection. IMUs measure acceleration and angular velocity. GNSS receivers provide global positioning information. Force, torque, tactile, temperature, pressure, and proximity sensors allow robots to perceive physical interactions and environmental conditions.

Each sensing modality captures only a partial view of reality. Cameras provide rich semantic information but struggle with direct depth estimation. LiDAR offers accurate geometric measurements but limited semantic understanding. IMUs provide high-frequency motion information but suffer from cumulative drift. GNSS systems provide global location but often lack sufficient precision for many robotic tasks. Because no single sensor can provide a complete representation of the world, modern robotic systems increasingly depend on multi-sensor perception architectures.

The challenge is not simply collecting sensor data but transforming it into meaningful representations. Raw measurements are often high-dimensional, noisy, asynchronous, and incomplete. The robot must determine its position, orientation, velocity, acceleration, and environmental context from these observations. This process is known as state estimation.

A state represents the set of variables necessary to describe the current condition of a system. For a mobile robot, the state may include position, orientation, linear velocity, angular velocity, wheel states, battery condition, and sensor status. For an autonomous vehicle, the state may additionally include road geometry, traffic participants, lane positions, and environmental dynamics. For a humanoid robot, state estimation may involve hundreds of variables describing joint positions, body posture, balance conditions, and contact forces.

State estimation attempts to infer these hidden variables from observable measurements. Since the true state of a system is rarely known directly, estimation algorithms combine sensor observations with mathematical models of system dynamics. The objective is to produce the most accurate representation possible despite uncertainty and noise.

Probabilistic reasoning plays a central role in state estimation. Instead of assuming that observations are perfectly accurate, modern estimation methods represent uncertainty explicitly. Bayesian estimation provides a mathematical framework for updating beliefs about the state of the world as new information becomes available. The robot continuously combines prior knowledge with incoming observations to refine its estimate of reality.

One of the most influential approaches in robotics is the Kalman Filter. The Kalman Filter estimates system states by combining predictions from dynamic models with measurements from sensors. It continuously predicts future states, compares those predictions against observations, and corrects estimation errors. Variants such as the Extended Kalman Filter and Unscented Kalman Filter are widely used in nonlinear robotic systems.

Particle Filters provide an alternative approach for highly nonlinear and uncertain environments. Instead of maintaining a single estimate, they represent multiple possible hypotheses regarding the robot's state. Through repeated prediction and resampling, the system gradually converges toward the most likely state representation. Particle Filters have become especially important in localization and autonomous navigation.

Sensor fusion extends state estimation by combining information from multiple sensors. Because different sensors possess complementary strengths and weaknesses, fusion often produces estimates that are more accurate, robust, and reliable than those generated by individual sensors. A typical autonomous robot may fuse camera data, LiDAR measurements, IMU signals, wheel odometry, and GNSS observations into a unified estimate of position and environment. This integrated approach enables robust operation even when individual sensors fail or become unreliable.

State estimation is closely connected to localization and mapping. Simultaneous Localization and Mapping (SLAM) can be viewed as an advanced state estimation problem in which the robot must estimate both its own position and the structure of an unknown environment simultaneously. Modern SLAM systems combine perception, sensor fusion, probabilistic inference, and optimization to generate consistent maps while tracking robot motion.

Recent advances in artificial intelligence have transformed state estimation. Deep learning techniques can extract higher-level representations from sensor data and improve robustness under challenging conditions. Neural networks can estimate depth, predict motion, identify landmarks, and perform semantic scene understanding. Learning-based state estimation increasingly complements traditional probabilistic methods, creating hybrid systems that combine the strengths of model-based reasoning and data-driven learning.

Real-time performance remains a critical requirement. State estimates must be updated continuously as new sensor information arrives. Delayed or inaccurate estimates can lead to navigation failures, unstable control, or unsafe behavior. Consequently, robotic systems often employ highly optimized estimation pipelines running on specialized computing hardware, including GPUs, edge AI accelerators, and real-time processors.

The importance of Sensing and State Estimation extends across every domain of robotics. Autonomous vehicles depend on accurate localization and environmental awareness. Drones require precise state estimation for stable flight. Industrial robots use sensor feedback to achieve precision and safety. Humanoid robots rely on body-state estimation to maintain balance and perform coordinated movements. Service robots use environmental perception to navigate complex human environments.

Ultimately, Sensing and State Estimation transform raw observations into understanding. Sensors provide the robot with access to the physical world, while estimation algorithms construct an internal representation of reality. This representation serves as the foundation for decision-making, planning, learning, control, and autonomous behavior. Without reliable sensing and accurate state estimation, intelligent robotic systems would be unable to perceive their environments, understand their situations, or interact effectively with the real world.

---

# 02_01 센싱과 상태 추정 (Sensing and State Estimation)

## 한글 번역

Sensing and State Estimation은 모든 지능형 로봇 시스템의 인지 기반을 형성한다. 로봇이 의사결정을 내리고, 행동을 계획하며, 물리적 세계와 상호작용하기 위해서는 먼저 자신의 상태와 주변 환경을 이해해야 한다. 이러한 이해는 센서가 생성하는 원시 데이터에서 직접 얻어지는 것이 아니라, 잡음과 불확실성을 포함한 관측값을 의미 있는 상태 정보로 변환하는 과정을 통해 형성된다. Perception-Action Loop에서 센싱은 외부 세계의 정보를 받아들이는 역할을 하며, 상태 추정은 그 정보를 행동 가능한 지식으로 변환한다. 따라서 Sensing and State Estimation은 Embodied AI와 Robotics를 구성하는 가장 핵심적인 기초 기술 중 하나이다.

현실 세계는 본질적으로 복잡하고 불확실하다. 센서는 현실을 완벽하게 측정하지 못한다. 카메라는 조명 변화, 그림자, 반사, 모션 블러의 영향을 받는다. LiDAR는 가려짐(Occlusion)이나 악천후 상황에서 측정이 제한될 수 있다. GPS는 다중경로 오차와 신호 손실을 경험할 수 있다. IMU는 시간이 지남에 따라 드리프트가 누적된다. 마이크는 주변 소음에 영향을 받는다. 모든 센서에는 한계와 오차가 존재하며, 따라서 지능형 시스템은 원시 측정값만으로 세계를 이해할 수 없다.

센싱은 로봇이 다양한 센서를 통해 환경과 자신의 상태에 대한 정보를 수집하는 과정이다. 센서는 로봇이 물리적 세계와 연결되는 창구 역할을 한다. 단안 카메라, 스테레오 카메라, RGB-D 카메라, 이벤트 카메라는 시각 정보를 제공한다. LiDAR는 3차원 공간 정보를 생성한다. 레이더는 악천후 환경에서도 안정적인 감지를 가능하게 한다. 초음파 센서는 근거리 장애물 탐지에 사용된다. IMU는 가속도와 각속도를 측정한다. GNSS는 전역 위치 정보를 제공한다. 또한 힘 센서, 토크 센서, 촉각 센서, 온도 센서, 압력 센서, 근접 센서 등은 물리적 상호작용과 환경 상태를 감지한다.

그러나 각각의 센서는 현실의 일부만을 관찰할 수 있다. 카메라는 풍부한 의미 정보를 제공하지만 정확한 거리 측정에는 한계가 있다. LiDAR는 정확한 기하학 정보를 제공하지만 의미적 이해 능력은 부족하다. IMU는 고속 운동 정보를 제공하지만 장기적으로는 오차가 누적된다. GNSS는 전역 위치를 제공하지만 로봇 제어에 필요한 정밀도를 항상 제공하지는 못한다. 이러한 이유로 현대 로봇은 다중 센서 기반의 인지 구조를 사용한다.

상태(State)는 시스템의 현재 상태를 설명하는 데 필요한 변수들의 집합이다. 이동 로봇의 경우 상태는 위치, 자세, 속도, 가속도, 배터리 상태 등을 포함할 수 있다. 자율주행차는 차선, 도로 구조, 주변 차량 상태까지 고려해야 한다. 휴머노이드 로봇은 수백 개의 관절 상태와 균형 정보를 동시에 추정해야 한다.

상태 추정은 이러한 숨겨진 상태 변수를 센서 관측으로부터 추론하는 과정이다. 실제 상태는 직접 측정할 수 없는 경우가 많기 때문에, 상태 추정 알고리즘은 센서 데이터와 시스템 동역학 모델을 결합하여 현재 상태를 계산한다.

상태 추정의 핵심은 확률적 추론이다. 현실 세계의 불확실성을 고려하기 위해 현대 추정 기법은 상태를 단일 값이 아닌 확률 분포로 표현한다. 베이지안 추정은 새로운 센서 정보가 들어올 때마다 기존 신념을 업데이트하는 수학적 틀을 제공한다. 이를 통해 로봇은 지속적으로 세계에 대한 이해를 개선할 수 있다.

가장 널리 사용되는 방법 중 하나는 칼만 필터(Kalman Filter)이다. 칼만 필터는 시스템 모델에 기반한 예측과 실제 센서 측정을 결합하여 상태를 추정한다. 미래 상태를 예측하고, 센서 측정값과 비교한 뒤 오차를 수정하는 과정을 반복한다. Extended Kalman Filter(EKF)와 Unscented Kalman Filter(UKF)는 비선형 로봇 시스템에서 널리 사용된다.

Particle Filter는 보다 복잡하고 불확실한 환경을 위한 대안적 접근법이다. 단일 상태가 아닌 여러 개의 상태 가설을 유지하면서 가장 가능성이 높은 상태를 점진적으로 찾아간다. 이 방법은 자율주행과 로봇 위치 추정 분야에서 매우 중요한 역할을 수행한다.

센서 융합(Sensor Fusion)은 상태 추정의 핵심 기술 중 하나이다. 서로 다른 센서들은 각기 다른 장점과 단점을 가지고 있기 때문에, 여러 센서 정보를 결합하면 더욱 정확하고 강인한 상태 추정이 가능해진다. 예를 들어 자율주행 로봇은 카메라, LiDAR, IMU, 휠 오도메트리, GNSS 정보를 통합하여 자신의 위치와 환경 상태를 추정한다.

상태 추정은 SLAM과도 밀접하게 연결된다. SLAM은 로봇의 위치와 환경 지도를 동시에 추정하는 문제로 볼 수 있다. 현대 SLAM 시스템은 센서 융합, 확률 추론, 최적화 기법을 결합하여 대규모 환경에서도 안정적인 위치 추정과 지도 생성을 수행한다.

최근에는 인공지능 기술이 상태 추정 분야를 크게 발전시키고 있다. 딥러닝은 센서 데이터에서 고수준 특징을 추출하고, 깊이 추정, 움직임 예측, 랜드마크 인식, 의미 기반 장면 이해를 수행할 수 있다. 이에 따라 전통적인 확률 기반 방법과 학습 기반 방법을 결합한 하이브리드 상태 추정 시스템이 등장하고 있다.

실시간성은 상태 추정의 중요한 요구사항이다. 상태 정보는 새로운 센서 데이터가 들어올 때마다 지속적으로 업데이트되어야 한다. 추정이 늦어지거나 부정확하면 주행 실패, 제어 불안정, 안전 문제로 이어질 수 있다. 따라서 로봇 시스템은 GPU, Edge AI 프로세서, 실시간 제어기를 활용하여 고속 상태 추정 파이프라인을 구축한다.

Sensing and State Estimation은 로보틱스 전 분야에서 핵심적인 역할을 수행한다. 자율주행차는 정확한 위치 추정과 환경 인식에 의존하며, 드론은 안정적인 비행을 위해 정밀한 상태 추정이 필요하다. 산업용 로봇은 정밀 작업과 안전성을 위해 센서 피드백을 활용한다. 휴머노이드 로봇은 균형 유지와 전신 제어를 위해 신체 상태를 지속적으로 추정한다. 서비스 로봇은 복잡한 인간 환경에서 이동하기 위해 환경 상태를 이해해야 한다.

결국 Sensing and State Estimation은 원시 데이터를 이해 가능한 정보로 변환하는 과정이다. 센서는 로봇에게 세상을 볼 수 있는 능력을 제공하고, 상태 추정은 그 관측값을 내부 세계 모델로 변환한다. 이 내부 표현은 의사결정, 계획, 학습, 제어, 자율 행동의 출발점이 된다. 신뢰할 수 있는 센싱과 정확한 상태 추정이 없다면 지능형 로봇은 자신의 위치를 알 수 없고, 환경을 이해할 수 없으며, 현실 세계에서 효과적으로 행동할 수 없다.

##  

## 02.02 Action Selection

![](images/image4.png){width="7.268055555555556in" height="7.268055555555556in"}

Action Selection is the decision-making component of the Perception-Action Loop. After a robot has perceived its environment and estimated its current state, it must determine what action to perform next. This process transforms perception into behavior and converts knowledge into physical interaction with the world. While sensing and state estimation answer the question of "What is happening?", action selection addresses the question of "What should I do now?". In embodied intelligence, this capability is fundamental because intelligent behavior emerges not merely from understanding the environment but from choosing actions that achieve desired goals under uncertainty, constraints, and changing conditions. Within the overall architecture of Embodied AI and Robotics, Action Selection serves as the bridge between perception and control, connecting environmental understanding with physical execution.

The need for action selection arises because most robotic systems operate in dynamic environments where multiple possible actions are available at any given moment. A mobile robot navigating a warehouse may choose between several routes to a destination. A humanoid robot interacting with humans may decide whether to move, speak, manipulate an object, or wait for additional information. An autonomous vehicle must continuously select acceleration, braking, steering, and lane-changing actions while responding to traffic conditions. In all these cases, intelligent behavior depends on choosing actions that maximize the likelihood of achieving desired objectives.

At its core, action selection is a process of mapping states to actions. The robot first receives an estimate of the current state generated by perception and state estimation systems. This state representation may include the robot's position, orientation, velocity, battery level, task status, environmental conditions, nearby objects, and other relevant information. The action selection system then evaluates possible actions and determines which action is most appropriate for the current situation.

Goals play a central role in action selection. Every intelligent agent operates according to objectives that define desired outcomes. Some goals are simple and immediate, such as avoiding an obstacle or reaching a target location. Other goals are complex and long-term, such as completing a delivery mission, assisting a human user, or performing a manufacturing task. The action selection process must continuously align behavior with these objectives while adapting to environmental changes.

Constraints are equally important. Real-world robots operate under physical, computational, safety, and operational limitations. A robot cannot instantly move in any direction, exceed its actuator capabilities, ignore safety boundaries, or violate mission requirements. Effective action selection must therefore balance goal achievement against available resources and operational restrictions. The best action is not necessarily the fastest or shortest one; it is the action that optimally satisfies objectives while respecting all relevant constraints.

One of the earliest approaches to action selection was rule-based decision making. In rule-based systems, predefined conditions trigger specific actions. For example, a robot may be programmed to stop when an obstacle is detected within a certain distance or to follow a predefined workflow when executing industrial tasks. Rule-based systems are interpretable, predictable, and computationally efficient, making them useful in structured environments. However, they struggle in complex situations where the number of possible scenarios becomes extremely large.

To address more sophisticated decision-making requirements, robotics increasingly relies on planning algorithms. Planning involves searching for a sequence of actions that leads from the current state to a desired goal state. Path planning algorithms such as A\*, Dijkstra's algorithm, and Rapidly-exploring Random Trees (RRT) generate feasible movement strategies for navigation tasks. Task planning systems organize high-level activities and determine how multiple actions should be coordinated to accomplish complex objectives. Planning enables robots to reason about future consequences rather than reacting only to immediate observations.

Optimization methods provide another important framework for action selection. Instead of searching through discrete possibilities, optimization-based approaches formulate action selection as a mathematical problem. The robot evaluates candidate actions according to objective functions that represent desired performance criteria. Factors such as efficiency, energy consumption, safety, comfort, travel time, and task completion probability can all be incorporated into optimization objectives. The resulting action is chosen because it maximizes overall utility or minimizes expected cost.

Decision-making under uncertainty introduces additional challenges. Real-world environments contain incomplete information, unpredictable events, and stochastic dynamics. Robots must often act without knowing the exact state of the world. Probabilistic decision-making frameworks address this problem by explicitly modeling uncertainty. Markov Decision Processes (MDPs) and Partially Observable Markov Decision Processes (POMDPs) provide mathematical frameworks for selecting actions under uncertain conditions. These models allow agents to reason about probabilities, future outcomes, and long-term rewards.

Reinforcement Learning has become one of the most influential approaches to action selection in modern AI. In reinforcement learning, an agent learns a policy that maps states to actions through trial-and-error interaction with the environment. Actions that lead to positive outcomes are reinforced, while actions producing negative outcomes are discouraged. Over time, the agent develops strategies that maximize cumulative reward. Reinforcement learning has achieved impressive results in robotics, game playing, manipulation, locomotion, and autonomous decision-making.

The emergence of deep learning has further transformed action selection. Deep neural networks can represent highly complex policies capable of operating in high-dimensional environments. Deep Reinforcement Learning combines representation learning with policy optimization, enabling robots to learn directly from sensory observations. Modern embodied AI systems increasingly use neural policies that integrate perception, planning, and action selection into unified architectures.

Hierarchical action selection provides an additional level of sophistication. Complex tasks often require decisions at multiple levels of abstraction. Strategic planning determines long-term goals. Tactical planning selects intermediate objectives. Operational control generates low-level motor commands. Hierarchical systems decompose decision-making across these levels, improving scalability and efficiency. This structure closely resembles human cognition, where high-level intentions guide lower-level actions.

Action selection is also closely connected to world models. By predicting future environmental states, world models allow robots to evaluate potential actions before executing them. Instead of relying solely on reactive behavior, the robot can mentally simulate possible outcomes and select actions with the highest expected benefit. This predictive capability significantly improves robustness, safety, and long-term performance.

Real-time operation is essential for action selection. Decisions often must be made within milliseconds, particularly in autonomous driving, drone navigation, industrial automation, and humanoid locomotion. Delayed decisions can lead to instability, collisions, or mission failure. Consequently, action selection systems must balance computational complexity with responsiveness.

The importance of action selection extends across all robotic domains. Autonomous vehicles use behavior planning systems to select driving actions. Industrial robots choose manipulation strategies for assembly and manufacturing tasks. Service robots determine how to interact with humans and navigate shared spaces. Drones select flight maneuvers in response to environmental conditions. Humanoid robots coordinate locomotion, balance, perception, and manipulation through continuous action selection processes.

Ultimately, Action Selection transforms perception into purposeful behavior. It is the mechanism through which an intelligent agent decides how to interact with the world. By combining goals, environmental understanding, planning, optimization, learning, and prediction, action selection enables robots to act autonomously and adaptively. Within the Perception-Action Loop, it serves as the central decision-making engine that converts knowledge into action and intention into reality.

---

# 02_02 행동 선택 (Action Selection)

## 한글 번역

Action Selection은 Perception-Action Loop에서 의사결정을 담당하는 핵심 구성 요소이다. 로봇이 환경을 인식하고 현재 상태를 추정한 후에는 다음에 어떤 행동을 수행할지 결정해야 한다. 이 과정은 인지를 행동으로 전환하고, 지식을 실제 물리적 상호작용으로 연결한다. 센싱과 상태 추정이 "현재 무슨 일이 일어나고 있는가?"라는 질문에 답한다면, 행동 선택은 "지금 무엇을 해야 하는가?"라는 질문에 답한다. 체화 지능에서 이러한 능력은 매우 중요하다. 지능은 단순히 환경을 이해하는 것에서 끝나는 것이 아니라, 목표를 달성하기 위해 적절한 행동을 선택하는 과정에서 나타나기 때문이다. Embodied AI와 Robotics 구조에서 Action Selection은 인지와 제어를 연결하는 핵심 다리 역할을 수행한다.

행동 선택이 필요한 이유는 대부분의 로봇 시스템이 다양한 행동 가능성이 존재하는 동적 환경에서 작동하기 때문이다. 물류창고를 이동하는 AMR은 여러 경로 중 하나를 선택해야 한다. 인간과 상호작용하는 휴머노이드 로봇은 이동할지, 말할지, 물체를 조작할지, 기다릴지를 결정해야 한다. 자율주행차는 주변 교통 상황을 고려하여 가속, 감속, 조향, 차선 변경과 같은 행동을 지속적으로 선택해야 한다. 이러한 모든 상황에서 지능적인 행동은 목표를 가장 효과적으로 달성할 수 있는 행동을 선택하는 능력에 달려 있다.

행동 선택의 본질은 상태(State)를 행동(Action)으로 매핑하는 과정이다. 로봇은 인지 시스템으로부터 현재 상태 정보를 전달받는다. 이 상태에는 위치, 자세, 속도, 배터리 상태, 작업 진행 상황, 주변 환경 정보, 객체 정보 등이 포함될 수 있다. 행동 선택 시스템은 가능한 행동들을 평가한 후 현재 상황에 가장 적합한 행동을 결정한다.

목표(Goal)는 행동 선택의 중심 요소이다. 모든 지능형 에이전트는 원하는 결과를 정의하는 목표를 가진다. 어떤 목표는 장애물 회피나 목표 지점 도달과 같이 단순하고 즉각적이다. 반면 배송 임무 수행, 인간 지원, 제조 작업 수행과 같은 목표는 복잡하고 장기적일 수 있다. 행동 선택 시스템은 환경 변화에 적응하면서도 항상 목표와 일치하는 행동을 선택해야 한다.

제약조건(Constraint) 또한 매우 중요하다. 실제 로봇은 물리적 한계, 연산 자원, 안전 규정, 운영 조건 등의 제한 속에서 동작한다. 로봇은 순간적으로 원하는 방향으로 이동할 수 없으며, 액추에이터의 한계를 초과할 수도 없고, 안전 규칙을 무시할 수도 없다. 따라서 행동 선택은 목표 달성과 제약조건 준수 사이의 균형을 찾아야 한다.

초기의 행동 선택 방식은 규칙 기반 시스템이었다. 이러한 시스템에서는 특정 조건이 만족되면 미리 정의된 행동이 수행된다. 예를 들어 일정 거리 내에 장애물이 발견되면 정지하도록 설정할 수 있다. 규칙 기반 접근법은 해석이 쉽고 예측 가능하지만, 복잡한 환경에서는 모든 상황을 규칙으로 정의하기 어렵다는 한계가 있다.

보다 복잡한 문제를 해결하기 위해 로봇은 계획(Planning) 알고리즘을 사용한다. 계획은 현재 상태에서 목표 상태로 이동하기 위한 행동 시퀀스를 찾는 과정이다. A\*, Dijkstra, RRT와 같은 경로 계획 알고리즘은 이동 경로를 생성한다. 작업 계획(Task Planning)은 여러 행동을 조합하여 복잡한 임무를 수행하도록 한다. 계획 시스템은 즉각적인 반응을 넘어 미래 결과를 고려할 수 있게 한다.

최적화(Optimization)는 행동 선택의 또 다른 중요한 접근 방식이다. 여기서는 행동 선택을 수학적 최적화 문제로 표현한다. 에너지 소비, 이동 시간, 안전성, 성공 확률과 같은 요소들을 목적 함수로 정의하고, 가장 높은 효용 또는 가장 낮은 비용을 갖는 행동을 선택한다.

현실 세계의 불확실성은 행동 선택을 더욱 어렵게 만든다. 로봇은 정확한 세계 상태를 알 수 없는 경우가 많으며, 예상치 못한 사건이 발생할 수 있다. 이를 해결하기 위해 MDP(Markov Decision Process)와 POMDP(Partially Observable Markov Decision Process) 같은 확률 기반 의사결정 모델이 사용된다. 이러한 모델은 미래 결과와 장기 보상을 고려한 행동 선택을 가능하게 한다.

강화학습(Reinforcement Learning)은 현대 AI에서 가장 영향력 있는 행동 선택 방법 중 하나이다. 에이전트는 환경과 상호작용하면서 상태와 행동의 관계를 학습한다. 좋은 결과를 만드는 행동은 강화되고, 나쁜 결과를 만드는 행동은 억제된다. 시간이 지나면서 에이전트는 누적 보상을 최대화하는 정책(Policy)을 학습하게 된다.

딥러닝의 발전은 행동 선택을 더욱 고도화하였다. 심층신경망은 복잡한 환경에서도 동작 가능한 정책을 학습할 수 있다. Deep Reinforcement Learning은 인지와 행동 선택을 통합하여 센서 데이터로부터 직접 행동 정책을 학습할 수 있도록 한다. 현대 Embodied AI는 점점 더 이러한 통합 신경망 구조를 활용하고 있다.

복잡한 작업은 계층적 행동 선택(Hierarchical Action Selection)을 필요로 한다. 장기 목표를 결정하는 전략 계층, 중간 목표를 관리하는 전술 계층, 실제 제어 명령을 생성하는 실행 계층이 존재한다. 이러한 계층 구조는 인간의 의사결정 과정과 유사하며 대규모 문제를 효율적으로 해결할 수 있게 한다.

행동 선택은 월드 모델(World Model)과도 밀접하게 연결된다. 월드 모델은 특정 행동이 미래에 어떤 결과를 초래할지를 예측한다. 로봇은 실제 행동을 수행하기 전에 여러 시나리오를 시뮬레이션하고 가장 유리한 결과를 제공하는 행동을 선택할 수 있다. 이러한 예측 능력은 안전성과 효율성을 크게 향상시킨다.

실시간성은 행동 선택에서 매우 중요하다. 자율주행차, 드론, 산업용 로봇, 휴머노이드 로봇은 수 밀리초 수준의 빠른 의사결정을 요구한다. 의사결정이 늦어지면 충돌이나 제어 실패가 발생할 수 있다. 따라서 행동 선택 시스템은 계산 복잡성과 응답 속도 사이에서 균형을 유지해야 한다.

Action Selection은 자율주행차, 산업용 로봇, 서비스 로봇, 드론, 휴머노이드 등 모든 로봇 분야에서 핵심 역할을 수행한다. 자율주행차는 주행 행동을 선택하고, 산업용 로봇은 조작 전략을 결정하며, 서비스 로봇은 인간과의 상호작용 방식을 결정한다. 드론은 비행 경로를 선택하고, 휴머노이드는 이동과 균형, 조작을 조정한다.

결국 Action Selection은 인지를 목적 지향적 행동으로 전환하는 메커니즘이다. 목표, 환경 이해, 계획, 최적화, 학습, 예측을 통합하여 로봇이 자율적이고 적응적으로 행동할 수 있도록 한다. Perception-Action Loop 안에서 Action Selection은 지식을 행동으로, 의도를 현실의 결과로 변환하는 핵심 의사결정 엔진이라고 할 수 있다.

##  

## 02.03 Feedback Control Loops

![](images/image5.png){width="7.268055555555556in" height="7.268055555555556in"}

Feedback Control Loops form the execution and stabilization layer of the Perception-Action Loop. After a robot has perceived its environment, estimated its state, and selected an appropriate action, it must physically execute that action in the real world. However, real-world execution is never perfect. Sensors contain noise, actuators have limitations, environmental conditions change continuously, and unexpected disturbances occur frequently. As a result, a robot cannot simply issue a command and assume the desired outcome will occur. Instead, it must continuously monitor the results of its actions, compare them with intended objectives, and generate corrective actions when deviations occur. This continuous process is known as feedback control, and it represents one of the most fundamental principles underlying robotics, automation, cyber-physical systems, and intelligent machines. Within the architecture of Embodied AI and Robotics, Feedback Control Loops connect high-level decision-making to reliable physical execution.

The concept of feedback control is rooted in the observation that every action produces consequences that can be measured and evaluated. When a mobile robot is instructed to move forward one meter, wheel slippage, uneven terrain, actuator imperfections, and external forces may cause the actual motion to differ from the intended motion. Similarly, when a robotic arm is commanded to grasp an object, mechanical tolerances, payload variations, and sensor uncertainty may prevent the manipulator from reaching the exact target position. Feedback control addresses these discrepancies by continuously measuring actual outcomes and correcting errors.

At the center of every feedback control loop lies the concept of error. Error is defined as the difference between the desired state and the actual state of the system. The desired state may represent a target position, velocity, orientation, force, temperature, pressure, or any other controlled variable. Sensors continuously measure the actual state, and the controller computes the difference between the target and measured values. This error signal becomes the basis for generating corrective control commands.

A typical feedback control system consists of several interconnected components. The reference input defines the desired state or objective. Sensors provide measurements of the actual system state. The controller evaluates the difference between desired and actual values. Actuators execute commands generated by the controller. The physical system, often referred to as the plant, responds to these actions. The resulting state is measured again, creating a closed-loop cycle that continuously repeats. Through this process, the system actively maintains desired behavior despite disturbances and uncertainty.

The primary advantage of feedback control is robustness. Open-loop systems operate without observing outcomes and therefore cannot compensate for errors or disturbances. In contrast, closed-loop systems continuously adapt their actions based on observed performance. This allows robots to operate reliably even when environmental conditions change unexpectedly. Feedback control enables stability, precision, adaptability, and resilience, all of which are essential for autonomous operation.

One of the most widely used feedback control methods is the Proportional-Integral-Derivative (PID) controller. PID control has become a foundational technology across robotics, industrial automation, aerospace systems, and process control. The proportional component generates corrective actions proportional to the current error. The integral component accumulates past errors and eliminates long-term offsets. The derivative component predicts future error trends by analyzing rates of change. Together, these mechanisms provide stable and responsive control behavior. Despite its conceptual simplicity, PID control remains one of the most successful control strategies ever developed.

As robotic systems become increasingly complex, more advanced control approaches are required. Model-Based Control incorporates mathematical descriptions of system dynamics into the control process. Instead of reacting solely to observed errors, model-based controllers predict future system behavior and compute actions that optimize performance. These methods can significantly improve accuracy and responsiveness, particularly in highly dynamic environments.

Model Predictive Control (MPC) represents one of the most influential modern control frameworks. MPC continuously predicts future states of the system over a finite time horizon. At each control step, the controller evaluates multiple possible action sequences and selects the one that best satisfies optimization objectives while respecting system constraints. Because MPC explicitly considers future consequences, it is particularly effective for autonomous vehicles, mobile robots, drones, and industrial automation systems operating under complex constraints.

Adaptive Control extends feedback control by allowing the controller itself to change over time. Real-world systems often experience variations in payload, mechanical wear, environmental conditions, and operating characteristics. Adaptive controllers identify these changes and automatically modify control parameters to maintain performance. This capability is especially important for robots operating in unstructured environments where precise models may not always be available.

Learning-Based Control represents the convergence of control theory and artificial intelligence. Reinforcement learning, imitation learning, and neural control policies allow robots to acquire control strategies directly from experience. Instead of relying entirely on manually designed models, learning-based controllers can adapt to highly complex dynamics and environments. Recent advances in deep reinforcement learning have enabled robots to learn locomotion, manipulation, balancing, and agile motion behaviors that would be difficult to design manually.

Feedback control operates across multiple levels of robotic systems. Low-level control regulates motors, joints, and actuators. Mid-level control coordinates motion, trajectory tracking, and navigation behaviors. High-level control manages task execution and mission objectives. These layers form hierarchical control architectures in which higher levels define goals while lower levels ensure accurate execution. This hierarchical organization enables scalable control of highly complex robotic systems.

Sensor feedback is critical to the effectiveness of control loops. Encoders measure joint positions and motor rotations. IMUs provide acceleration and orientation information. Force and torque sensors detect physical interactions. Cameras and LiDAR systems provide environmental feedback. State estimation algorithms integrate these measurements into coherent representations that controllers can use for decision-making. The quality of sensor information directly influences control performance.

One of the most important goals of feedback control is stability. A stable system returns to desired operating conditions after disturbances occur. An unstable system may oscillate, diverge, or become unsafe. Control theory provides mathematical tools for analyzing stability, robustness, controllability, and observability. These concepts are essential for ensuring safe and reliable operation in autonomous systems.

Feedback control is particularly important in mobile robotics. Autonomous vehicles continuously adjust steering, acceleration, and braking to follow desired trajectories. Drones regulate attitude, altitude, and position while responding to wind disturbances. Humanoid robots maintain balance through rapid control adjustments. Industrial robots achieve precise positioning and manipulation through continuous error correction. Without feedback control, these systems would be unable to function safely and accurately.

The rise of Embodied AI has expanded the role of feedback control beyond traditional engineering applications. Modern intelligent agents integrate perception, planning, learning, and control into unified architectures. Feedback loops now connect not only physical variables but also cognitive processes. Perception influences decisions, decisions generate actions, actions alter the environment, and environmental changes create new perceptions. Control therefore becomes a fundamental mechanism linking intelligence to physical embodiment.

Real-time performance remains a critical requirement for feedback control systems. Control loops often operate at frequencies ranging from tens to thousands of updates per second. Even small delays can degrade stability and responsiveness. Consequently, robotic systems employ real-time operating systems, dedicated controllers, high-speed communication networks, and specialized hardware accelerators to support reliable control execution.

Ultimately, Feedback Control Loops transform intended actions into reliable outcomes. They provide the mechanism through which robots compensate for uncertainty, correct errors, maintain stability, and achieve goals in dynamic environments. Within the Perception-Action Loop, feedback control serves as the bridge between decision and execution, ensuring that intelligent behavior can be realized safely and effectively in the physical world.

---

# 02_03 피드백 제어 루프 (Feedback Control Loops)

## 한글 번역

Feedback Control Loops는 Perception-Action Loop에서 실행과 안정화를 담당하는 계층이다. 로봇이 환경을 인식하고, 상태를 추정하며, 적절한 행동을 선택한 이후에는 실제 물리 세계에서 해당 행동을 수행해야 한다. 그러나 현실 세계에서의 실행은 결코 완벽하지 않다. 센서에는 잡음이 존재하고, 액추에이터에는 한계가 있으며, 환경은 지속적으로 변화하고, 예기치 못한 외란이 발생한다. 따라서 로봇은 단순히 명령을 내리고 원하는 결과가 자동으로 발생할 것이라고 가정할 수 없다. 대신 행동의 결과를 지속적으로 관찰하고, 목표와 비교하며, 오차가 발생하면 이를 수정해야 한다. 이러한 과정이 바로 피드백 제어이며, 로보틱스와 자동화 시스템의 가장 핵심적인 원리 중 하나이다. Embodied AI와 Robotics 구조에서 Feedback Control Loops는 고수준 의사결정과 실제 물리적 실행을 연결하는 역할을 수행한다.

피드백 제어의 핵심 개념은 모든 행동이 측정 가능한 결과를 만든다는 사실에 기반한다. 예를 들어 이동 로봇이 1미터 전진하라는 명령을 받았을 때 바퀴 미끄러짐, 지면 상태, 모터 오차, 외부 힘 등으로 인해 실제 이동 거리는 목표와 다를 수 있다. 로봇 팔이 특정 위치의 물체를 잡으려 할 때도 기계적 오차와 센서 불확실성 때문에 정확한 위치에 도달하지 못할 수 있다. 피드백 제어는 이러한 차이를 측정하고 지속적으로 수정한다.

피드백 제어의 중심에는 오차(Error) 개념이 있다. 오차는 목표 상태와 실제 상태의 차이를 의미한다. 목표 상태는 위치, 속도, 자세, 힘, 온도, 압력 등 다양한 변수일 수 있다. 센서는 실제 상태를 측정하고, 제어기는 목표와 실제 값의 차이를 계산한다. 이후 이 오차를 기반으로 수정 명령을 생성한다.

일반적인 피드백 제어 시스템은 목표값(Reference), 센서(Sensor), 제어기(Controller), 액추에이터(Actuator), 그리고 제어 대상 시스템(Plant)으로 구성된다. 센서는 현재 상태를 측정하고, 제어기는 오차를 계산하여 보정 명령을 생성한다. 액추에이터는 이를 실행하며, 결과는 다시 센서에 의해 측정된다. 이러한 폐루프 구조가 지속적으로 반복되면서 시스템은 목표 상태를 유지한다.

피드백 제어의 가장 큰 장점은 강인성(Robustness)이다. 개루프(Open Loop) 시스템은 결과를 확인하지 않기 때문에 외란이나 오차를 수정할 수 없다. 반면 폐루프(Closed Loop) 시스템은 실제 결과를 지속적으로 관찰하기 때문에 환경 변화에도 적응할 수 있다. 이러한 특성 덕분에 피드백 제어는 안정성, 정확성, 적응성, 신뢰성을 제공한다.

가장 널리 사용되는 제어 기법은 PID 제어기이다. PID는 비례(Proportional), 적분(Integral), 미분(Derivative) 요소를 결합한다. 비례 제어는 현재 오차에 비례한 보정을 수행한다. 적분 제어는 과거 오차를 누적하여 장기적인 편차를 제거한다. 미분 제어는 오차 변화율을 이용하여 미래의 오차를 예측한다. 이 세 요소를 조합함으로써 안정적이고 빠른 제어가 가능해진다.

로봇 시스템이 복잡해질수록 보다 정교한 제어 방식이 필요하다. 모델 기반 제어(Model-Based Control)는 시스템의 동역학 모델을 활용하여 미래 상태를 예측하고 제어 입력을 계산한다. 이를 통해 단순한 오차 보정보다 높은 성능을 달성할 수 있다.

모델 예측 제어(Model Predictive Control, MPC)는 현대 제어 분야에서 가장 중요한 기법 중 하나이다. MPC는 일정 시간 범위 내의 미래 상태를 예측하고, 여러 가능한 행동 시퀀스를 평가한 뒤 최적의 행동을 선택한다. MPC는 미래 결과와 제약조건을 동시에 고려하기 때문에 자율주행차, 드론, 이동 로봇, 산업 자동화 분야에서 널리 사용된다.

적응 제어(Adaptive Control)는 제어기 자체가 변화할 수 있도록 한다. 실제 시스템은 하중 변화, 마모, 환경 변화 등에 의해 특성이 변한다. 적응 제어기는 이러한 변화를 자동으로 감지하고 제어 파라미터를 수정하여 성능을 유지한다.

학습 기반 제어(Learning-Based Control)는 제어 이론과 인공지능의 융합이다. 강화학습, 모방학습, 신경망 기반 정책은 경험을 통해 제어 전략을 학습할 수 있다. 최근에는 딥 강화학습을 활용하여 보행, 균형 유지, 조작, 민첩한 움직임과 같은 복잡한 동작을 학습하는 사례가 증가하고 있다.

피드백 제어는 다양한 계층에서 동작한다. 저수준 제어는 모터와 관절을 제어하고, 중간 계층은 경로 추종과 이동을 담당하며, 상위 계층은 임무 수행과 목표 관리를 담당한다. 이러한 계층적 구조는 복잡한 시스템을 효율적으로 제어할 수 있도록 한다.

센서 피드백은 제어 성능을 결정하는 핵심 요소이다. 엔코더는 모터 회전을 측정하고, IMU는 자세와 가속도를 제공한다. 힘 센서와 토크 센서는 물리적 상호작용을 감지한다. 카메라와 LiDAR는 환경 상태를 제공한다. 상태 추정 시스템은 이러한 정보를 통합하여 제어기에 전달한다.

피드백 제어의 중요한 목표 중 하나는 안정성(Stability)이다. 안정적인 시스템은 외란이 발생해도 목표 상태로 복귀할 수 있다. 반면 불안정한 시스템은 진동하거나 발산하며 위험한 상태에 빠질 수 있다. 제어 이론은 안정성, 강인성, 제어 가능성, 관측 가능성을 분석하기 위한 수학적 도구를 제공한다.

피드백 제어는 이동 로봇 분야에서 특히 중요하다. 자율주행차는 조향, 가속, 제동을 지속적으로 조정한다. 드론은 바람과 외란에 대응하며 자세와 위치를 유지한다. 휴머노이드 로봇은 균형을 유지하기 위해 수백 번의 제어 업데이트를 수행한다. 산업용 로봇은 정밀한 위치 제어를 통해 고품질 작업을 수행한다.

Embodied AI 시대에는 피드백 제어의 역할이 더욱 확대되고 있다. 현대 지능형 시스템은 인지, 계획, 학습, 제어를 하나의 통합 구조로 연결한다. 인지는 의사결정에 영향을 주고, 의사결정은 행동을 생성하며, 행동은 환경을 변화시키고, 변화된 환경은 다시 인지로 연결된다. 따라서 제어는 단순한 기계적 조정이 아니라 지능과 물리적 세계를 연결하는 핵심 메커니즘이 된다.

실시간성은 피드백 제어에서 필수적이다. 제어 루프는 초당 수십 회에서 수천 회까지 반복적으로 실행된다. 작은 지연도 안정성과 성능을 저하시킬 수 있다. 따라서 로봇 시스템은 실시간 운영체제, 전용 제어기, 고속 통신망, 하드웨어 가속기를 활용한다.

결론적으로 Feedback Control Loops는 의도된 행동을 실제 결과로 변환하는 핵심 기술이다. 이는 불확실성을 보상하고, 오차를 수정하며, 안정성을 유지하고, 목표를 달성할 수 있도록 한다. Perception-Action Loop에서 피드백 제어는 의사결정과 실행을 연결하는 다리 역할을 수행하며, 지능형 로봇이 현실 세계에서 안전하고 효과적으로 동작할 수 있도록 만드는 핵심 메커니즘이다.

##  

## 02.04 Closed Loop Learning

![](images/image6.png){width="7.268055555555556in" height="7.268055555555556in"}

Closed-Loop Learning represents the learning and adaptation mechanism of the Perception-Action Loop. While perception provides awareness of the environment, action selection determines what to do, and feedback control ensures reliable execution, closed-loop learning enables a robot to improve its behavior over time through experience. It is the process through which an intelligent system continuously observes the outcomes of its actions, evaluates success and failure, updates its internal models, and modifies future behavior accordingly. In biological organisms, this capability is fundamental to adaptation and intelligence. Humans and animals learn by interacting with the world, observing consequences, and adjusting future actions. Embodied AI seeks to replicate this capability in artificial systems, making Closed-Loop Learning one of the most important foundations of autonomous intelligence. Within the architecture of Embodied AI and Robotics, Closed-Loop Learning connects perception, decision-making, action, feedback, and adaptation into a unified developmental process.

Traditional robotic systems were often designed using fixed rules, predefined behaviors, and manually engineered control strategies. Such systems could perform well in structured environments but struggled when conditions changed unexpectedly. Any modification required human intervention, reprogramming, or redesign. Closed-loop learning introduces a fundamentally different paradigm. Instead of relying solely on predefined knowledge, the robot continuously acquires knowledge from interaction with the environment. Learning becomes an ongoing process rather than a one-time design activity.

The core principle of closed-loop learning is experience-driven adaptation. Every action performed by a robot generates consequences. These consequences are observed through sensors and interpreted through perception systems. The robot compares expected outcomes with actual outcomes and evaluates the quality of its behavior. The resulting information is then used to modify internal representations, policies, models, or control parameters. Future actions are therefore influenced by past experience, creating a self-improving feedback cycle.

A typical closed-loop learning process begins with perception. The robot observes its current state and surrounding environment. Based on this information, an action selection mechanism chooses an action according to current goals and policies. The selected action is executed through actuators and control systems. The environment responds to the action, generating new observations. These observations are compared against expectations or objectives. Learning algorithms then update internal parameters based on observed discrepancies, rewards, or performance metrics. The updated system subsequently influences future perception, decision-making, and action selection.

One of the most influential frameworks for closed-loop learning is Reinforcement Learning. In reinforcement learning, an agent interacts with an environment and receives rewards or penalties based on its actions. The objective is to discover policies that maximize long-term cumulative reward. Through repeated interaction, the agent gradually learns which actions lead to desirable outcomes and which actions should be avoided. Reinforcement learning naturally fits the perception-action cycle because learning emerges directly from environmental feedback rather than explicit supervision.

The reinforcement learning framework consists of states, actions, rewards, policies, and value functions. States represent the current situation of the agent. Actions correspond to possible behaviors. Rewards quantify the desirability of outcomes. Policies define action-selection strategies, while value functions estimate future expected rewards. Through exploration and exploitation, the agent continuously refines its behavior. This process enables autonomous skill acquisition without requiring manually programmed solutions.

Exploration plays a critical role in closed-loop learning. A robot cannot improve if it only repeats known behaviors. It must occasionally try new actions to discover potentially better solutions. However, excessive exploration can reduce efficiency or introduce risks. Effective learning systems balance exploration and exploitation, allowing agents to acquire new knowledge while maintaining acceptable performance. This balance is one of the central challenges in autonomous learning systems.

Beyond reinforcement learning, self-supervised learning has emerged as an important approach for closed-loop adaptation. In self-supervised learning, the robot generates its own learning signals from sensory experiences. Instead of relying on externally labeled data, the system learns predictive relationships within its observations. For example, a robot may predict future sensor readings, estimate object motion, or infer missing information from multimodal inputs. Prediction errors then become learning signals that improve internal representations.

Imitation learning provides another pathway for closed-loop learning. Robots observe demonstrations performed by humans or expert systems and learn behavioral policies from these examples. Once deployed, the robot continues refining its behavior through interaction with the environment. This combination of demonstration and adaptation allows robots to acquire complex skills more efficiently than pure trial-and-error learning.

World models play an increasingly important role in modern closed-loop learning systems. Rather than learning exclusively from real-world interaction, robots can construct predictive models of environmental dynamics. These models enable simulation of future scenarios, evaluation of candidate actions, and generation of synthetic experiences. Learning can therefore occur both in the physical world and within internal simulations. This capability significantly improves learning efficiency and reduces the need for costly real-world experimentation.

Simulation environments have become essential tools for closed-loop learning. Digital twins, physics simulators, and virtual environments allow robots to accumulate experience rapidly and safely. Reinforcement learning agents can perform millions of simulated interactions before deployment in real-world systems. Techniques such as sim-to-real transfer help bridge the gap between virtual learning and physical execution, enabling learned behaviors to generalize across environments.

Closed-loop learning also supports adaptation to nonstationary environments. Real-world conditions are constantly changing. Sensor characteristics drift, mechanical components wear out, tasks evolve, and environmental conditions vary. Static models become outdated over time. Closed-loop learning enables continuous adaptation by updating internal representations whenever new information becomes available. This capability is particularly important for long-duration autonomous systems operating in unpredictable environments.

Lifelong learning extends closed-loop adaptation across an agent's entire operational lifetime. Rather than learning a fixed task and stopping, the robot continuously accumulates knowledge, skills, and experience. New tasks can be learned without completely forgetting previous knowledge. This remains a major research challenge because many machine learning systems suffer from catastrophic forgetting when learning new information. Developing robust lifelong learning mechanisms is considered a key step toward advanced embodied intelligence.

The integration of deep learning has dramatically expanded the capabilities of closed-loop learning. Deep neural networks can represent highly complex perception, prediction, and policy functions. Deep reinforcement learning combines representation learning with experience-driven optimization. End-to-end learning architectures allow robots to directly map sensory observations to actions while continuously improving through feedback. These approaches have enabled breakthroughs in locomotion, manipulation, navigation, autonomous driving, and human-robot interaction.

Safety remains a critical concern in closed-loop learning systems. Because learning occurs through interaction, mistakes are inevitable. In physical robots, unsafe actions can damage equipment, harm humans, or create operational failures. Safe reinforcement learning, constrained optimization, human oversight, and safety-aware learning architectures seek to ensure that adaptation occurs within acceptable operational boundaries.

Closed-loop learning is particularly important for embodied intelligence because the physical world is too complex to model perfectly in advance. Robots must adapt to unique situations, unforeseen conditions, and evolving environments. Learning allows behavior to emerge from experience rather than relying entirely on prior knowledge. This characteristic makes embodied systems more flexible, resilient, and autonomous.

From a broader perspective, closed-loop learning serves as the developmental engine of intelligent systems. Perception generates observations. Actions create consequences. Feedback provides evaluation. Learning updates internal knowledge. Improved knowledge leads to better decisions and more effective actions. This cycle continuously repeats, enabling progressive improvement over time.

Ultimately, Closed-Loop Learning transforms robots from programmable machines into adaptive agents. It enables systems to learn from experience, refine behavior, acquire new skills, and improve performance throughout their operational lifetime. Within the Perception-Action Loop, it provides the mechanism through which intelligence evolves, adapts, and grows. As a result, closed-loop learning is widely regarded as one of the essential foundations of future Embodied AI, autonomous robotics, and ultimately artificial general intelligence.

---

# 02_04 폐루프 학습 (Closed-Loop Learning)

## 한글 번역

Closed-Loop Learning은 Perception-Action Loop에서 학습과 적응을 담당하는 핵심 메커니즘이다. 인지가 환경을 이해하게 하고, 행동 선택이 무엇을 할지 결정하며, 피드백 제어가 행동을 안정적으로 실행하도록 만든다면, 폐루프 학습은 로봇이 경험을 통해 스스로 성능을 향상시키도록 만든다. 이는 지능형 시스템이 자신의 행동 결과를 관찰하고, 성공과 실패를 평가하며, 내부 모델을 수정하고, 미래 행동을 개선하는 과정이다. 생물학적 지능에서 이러한 능력은 적응과 학습의 핵심이다. 인간과 동물은 환경과 상호작용하면서 결과를 관찰하고 미래 행동을 수정한다. Embodied AI는 이러한 과정을 인공 시스템에서 구현하고자 하며, 따라서 Closed-Loop Learning은 자율 지능의 가장 중요한 기반 기술 중 하나로 간주된다. Embodied AI와 Robotics 구조에서 폐루프 학습은 인지, 의사결정, 행동, 피드백, 적응을 하나의 통합된 발전 과정으로 연결한다.

전통적인 로봇 시스템은 주로 규칙 기반 제어와 사전 정의된 행동에 의존하였다. 이러한 시스템은 정형화된 환경에서는 효과적이었지만 환경이 변화하면 쉽게 한계를 드러냈다. 새로운 상황에 대응하기 위해서는 인간이 직접 재설계하거나 재프로그래밍해야 했다. 폐루프 학습은 이러한 접근 방식을 근본적으로 변화시킨다. 로봇은 사전에 주어진 지식만 사용하는 것이 아니라 환경과의 상호작용을 통해 지속적으로 새로운 지식을 획득한다. 학습은 설계 단계에서 끝나는 것이 아니라 운영 과정 전체에 걸쳐 계속된다.

폐루프 학습의 핵심 원리는 경험 기반 적응이다. 로봇이 수행하는 모든 행동은 결과를 생성한다. 이러한 결과는 센서를 통해 관찰되고 인지 시스템에 의해 해석된다. 로봇은 예상했던 결과와 실제 결과를 비교하고 자신의 행동 품질을 평가한다. 이후 학습 알고리즘은 내부 모델, 정책, 제어 파라미터를 수정한다. 따라서 미래 행동은 과거 경험의 영향을 받으며, 이러한 과정이 반복되면서 시스템은 지속적으로 개선된다.

일반적인 폐루프 학습 과정은 인지에서 시작된다. 로봇은 현재 상태와 주변 환경을 관찰한다. 행동 선택 시스템은 목표와 현재 정책에 따라 행동을 결정한다. 선택된 행동은 액추에이터를 통해 실행된다. 환경은 이에 반응하며 새로운 관측 정보를 생성한다. 로봇은 이러한 결과를 기대값이나 목표와 비교한다. 이후 학습 알고리즘은 오차, 보상, 성능 지표를 기반으로 내부 파라미터를 업데이트한다. 이렇게 수정된 지식은 다음 의사결정과 행동 선택에 반영된다.

강화학습(Reinforcement Learning)은 폐루프 학습을 대표하는 가장 중요한 프레임워크이다. 강화학습에서 에이전트는 환경과 상호작용하며 보상 또는 패널티를 받는다. 목표는 장기적인 누적 보상을 최대화하는 정책을 학습하는 것이다. 반복적인 상호작용을 통해 에이전트는 어떤 행동이 좋은 결과를 만들고 어떤 행동이 나쁜 결과를 만드는지 학습한다. 강화학습은 환경 피드백을 통해 직접 학습한다는 점에서 Perception-Action Loop와 매우 자연스럽게 연결된다.

강화학습은 상태(State), 행동(Action), 보상(Reward), 정책(Policy), 가치 함수(Value Function)로 구성된다. 상태는 현재 상황을 나타내고, 행동은 가능한 선택지를 의미한다. 보상은 결과의 바람직함을 수치화한다. 정책은 행동 선택 전략이며, 가치 함수는 미래 보상을 예측한다. 에이전트는 탐색(Exploration)과 활용(Exploitation)을 반복하면서 점진적으로 더 나은 행동 전략을 학습한다.

탐색은 폐루프 학습에서 매우 중요하다. 로봇이 기존 행동만 반복한다면 새로운 지식을 얻을 수 없다. 더 나은 해결책을 발견하기 위해서는 새로운 행동을 시도해야 한다. 그러나 지나친 탐색은 위험과 비효율을 초래할 수 있다. 따라서 효과적인 학습 시스템은 탐색과 활용 사이의 균형을 유지해야 한다.

자기지도학습(Self-Supervised Learning)은 또 다른 중요한 폐루프 학습 방법이다. 여기서는 외부 라벨 없이 로봇 스스로 학습 신호를 생성한다. 예를 들어 미래 센서 값을 예측하거나, 물체의 움직임을 추정하거나, 누락된 정보를 복원하는 과정에서 발생하는 예측 오차가 학습 신호로 사용된다. 이를 통해 로봇은 대량의 비라벨 데이터로부터 지식을 획득할 수 있다.

모방학습(Imitation Learning)은 인간이나 전문가 시스템의 시연을 관찰하여 행동 정책을 학습하는 방식이다. 이후 실제 환경에서 상호작용하면서 정책을 지속적으로 개선한다. 이는 순수한 시행착오 기반 학습보다 더 빠르게 복잡한 기술을 습득할 수 있도록 해준다.

최근에는 월드 모델(World Model)이 폐루프 학습의 중요한 요소로 부상하고 있다. 로봇은 환경의 동적 특성을 학습하여 미래를 예측하는 내부 모델을 구축한다. 이를 통해 실제 행동을 수행하기 전에 다양한 시나리오를 시뮬레이션할 수 있다. 결과적으로 학습은 물리적 환경뿐 아니라 내부 시뮬레이션 환경에서도 이루어질 수 있으며, 이는 학습 효율을 크게 향상시킨다.

시뮬레이션 환경은 폐루프 학습을 가속하는 핵심 도구이다. 디지털 트윈과 물리 시뮬레이터를 활용하면 실제 로봇을 손상시키지 않고 수백만 번의 학습을 수행할 수 있다. Sim-to-Real 기술은 시뮬레이션에서 학습한 정책을 실제 환경으로 이전할 수 있도록 지원한다.

폐루프 학습은 변화하는 환경에 대한 적응 능력도 제공한다. 실제 환경은 끊임없이 변화한다. 센서는 노화되고, 기계 부품은 마모되며, 작업 요구사항도 달라진다. 정적인 모델은 시간이 지나면 정확성을 잃게 된다. 폐루프 학습은 새로운 정보가 들어올 때마다 내부 모델을 업데이트하여 지속적인 적응을 가능하게 한다.

평생학습(Lifelong Learning)은 이러한 적응 과정을 로봇의 전체 수명 동안 확장한다. 로봇은 단일 작업만 학습하는 것이 아니라 새로운 기술과 지식을 계속 축적한다. 중요한 연구 과제 중 하나는 새로운 학습이 기존 지식을 잊어버리는 치명적 망각(Catastrophic Forgetting)을 방지하는 것이다.

딥러닝은 폐루프 학습의 가능성을 크게 확장하였다. 심층신경망은 복잡한 인지, 예측, 정책 함수를 표현할 수 있다. 딥 강화학습은 표현 학습과 경험 기반 최적화를 결합하여 이동, 조작, 내비게이션, 자율주행, 인간-로봇 상호작용 분야에서 획기적인 성과를 만들어냈다.

안전성은 폐루프 학습에서 매우 중요한 문제이다. 학습 과정에서는 필연적으로 실수가 발생한다. 실제 로봇에서 이러한 실수는 장비 손상이나 안전사고로 이어질 수 있다. 이를 해결하기 위해 안전 강화학습(Safe RL), 제약 기반 최적화, 인간 감독, 안전 중심 학습 구조가 연구되고 있다.

Embodied AI에서 폐루프 학습이 중요한 이유는 현실 세계가 너무 복잡하여 사전에 완벽하게 모델링할 수 없기 때문이다. 로봇은 예상하지 못한 상황과 변화하는 환경에 적응해야 한다. 학습은 행동이 단순히 설계된 것이 아니라 경험을 통해 진화하도록 만든다. 이러한 특성은 로봇을 더욱 유연하고 강인하며 자율적인 시스템으로 만든다.

더 넓은 관점에서 폐루프 학습은 지능형 시스템의 발전 엔진이라고 할 수 있다. 인지는 관찰을 제공하고, 행동은 결과를 만들며, 피드백은 평가를 제공하고, 학습은 내부 지식을 수정한다. 향상된 지식은 더 나은 의사결정과 행동으로 이어진다. 이러한 순환이 반복되면서 시스템은 지속적으로 발전한다.

결국 Closed-Loop Learning은 로봇을 단순한 프로그래밍된 기계에서 적응 가능한 지능형 에이전트로 변화시킨다. 이는 경험으로부터 학습하고, 행동을 개선하며, 새로운 기술을 습득하고, 전체 수명 동안 성능을 향상시키는 능력을 제공한다. Perception-Action Loop 안에서 폐루프 학습은 지능이 성장하고 진화하는 메커니즘이며, 미래의 Embodied AI, 자율 로봇, 나아가 AGI를 실현하기 위한 핵심 기반 기술로 평가받고 있다.

##  

## 02.05 Real Time Robot Behavior

![](images/image7.png){width="7.268055555555556in" height="7.268055555555556in"}

Real-Time Robot Behavior represents the operational realization of the Perception-Action Loop in physical robotic systems. While sensing provides environmental information, state estimation constructs an understanding of the world, action selection determines appropriate responses, feedback control ensures accurate execution, and closed-loop learning enables adaptation, real-time behavior integrates all of these capabilities into a continuously operating autonomous system. It is the stage where perception becomes action, intelligence becomes behavior, and computation becomes physical interaction. Within Embodied AI and Robotics, Real-Time Robot Behavior is the ultimate manifestation of embodied intelligence because it determines how effectively a robot can operate in dynamic and unpredictable environments. The success of an autonomous system is ultimately measured not by the sophistication of its algorithms but by its ability to exhibit reliable, safe, and intelligent behavior in real time.

The concept of real-time behavior originates from the requirement that robotic systems must interact with the world while events are occurring. Unlike offline systems that can process data without strict timing constraints, robots operate in environments where delayed responses may lead to performance degradation, mission failure, or safety hazards. A mobile robot navigating through a crowded warehouse cannot pause for several seconds to decide how to avoid an obstacle. An autonomous vehicle must react immediately to changing traffic conditions. A humanoid robot maintaining balance must continuously adjust its posture within milliseconds. Real-time operation therefore requires that perception, decision-making, control, and execution occur within bounded time intervals.

At the core of real-time robot behavior lies the principle of continuous perception. Sensors generate streams of data that describe the robot's surroundings and internal state. Cameras capture visual information, LiDAR systems provide spatial measurements, IMUs report motion dynamics, and force sensors monitor physical interactions. These data streams arrive continuously and must be processed without interruption. Real-time behavior depends on maintaining an up-to-date understanding of the environment at all times.

State estimation transforms these sensor observations into meaningful representations of reality. The robot continuously estimates its position, orientation, velocity, environmental conditions, and task-related variables. Because the environment is constantly changing, state estimation must also operate continuously. Outdated state information can lead to incorrect decisions and unsafe actions. Therefore, real-time systems require low-latency estimation pipelines capable of updating world models at high frequency.

Action selection occurs immediately after state estimation. The robot evaluates current objectives, environmental constraints, and operational requirements to determine the most appropriate action. In real-time systems, this process must balance decision quality with computational speed. An optimal decision that arrives too late may be less valuable than a slightly suboptimal decision delivered immediately. Consequently, real-time behavior often requires efficient planning algorithms, hierarchical decision-making architectures, and computational approximations that ensure responsiveness.

Control systems translate selected actions into physical movement. Motor commands are generated and executed through actuators that affect the robot's interaction with the world. Feedback control loops continuously monitor execution quality and correct deviations from desired behavior. This process may occur hundreds or thousands of times per second. High-frequency control is particularly important for balancing robots, drones, robotic manipulators, and autonomous vehicles, where even small delays can compromise stability and safety.

Real-time behavior is inherently multidisciplinary because it requires coordination across sensing, computation, communication, planning, learning, and control. These subsystems cannot operate independently. They must function as an integrated architecture in which information flows efficiently between components. Perception influences decision-making, decisions influence actions, actions change the environment, and environmental changes generate new perceptions. The entire system operates as a continuously evolving closed-loop process.

Timing is one of the defining characteristics of real-time robotic systems. Real-time performance is typically categorized into hard real-time, firm real-time, and soft real-time behavior. Hard real-time systems require strict timing guarantees, where missed deadlines are unacceptable. Examples include flight control systems, safety-critical autonomous vehicles, and industrial safety mechanisms. Firm real-time systems tolerate occasional delays but experience reduced performance when deadlines are missed. Soft real-time systems prioritize responsiveness but can continue operating even when timing constraints are occasionally violated. Different robotic applications require different levels of temporal precision depending on safety and operational requirements.

Latency plays a critical role in real-time behavior. Latency refers to the delay between sensing an event and producing an appropriate response. Excessive latency can create instability, reduce accuracy, and compromise safety. For example, a drone experiencing delayed control responses may become unstable in turbulent conditions. An autonomous vehicle with high perception latency may fail to react appropriately to sudden obstacles. Minimizing latency is therefore a central objective of robotic system design.

Computational efficiency is essential for maintaining real-time performance. Modern robots process enormous volumes of sensor data while simultaneously executing perception algorithms, localization systems, planning modules, learning models, and control loops. Achieving real-time operation often requires specialized computing architectures such as GPUs, edge AI accelerators, FPGAs, and real-time processors. Distributed computing frameworks further enable workload sharing across multiple computational resources.

Communication infrastructure also influences real-time behavior. In many robotic systems, information must flow between sensors, controllers, actuators, cloud services, and fleet management systems. Communication delays, packet loss, and bandwidth limitations can significantly affect system responsiveness. Consequently, robotic architectures often employ deterministic communication protocols, time synchronization mechanisms, and low-latency networking technologies to maintain reliable operation.

Learning increasingly contributes to real-time behavior. Traditionally, learning occurred offline and behavior execution occurred online. Modern embodied systems increasingly integrate learning directly into operational loops. Online learning, adaptive control, reinforcement learning, and continual learning enable robots to modify behavior while interacting with the environment. However, integrating learning into real-time systems introduces additional challenges because adaptation must occur without compromising safety or responsiveness.

Real-time behavior is particularly important for autonomous navigation. Mobile robots continuously perceive obstacles, estimate positions, plan paths, and execute motion commands while moving through dynamic environments. Autonomous vehicles perform similar processes at significantly higher speeds and under stricter safety requirements. Drones must maintain flight stability while simultaneously navigating, avoiding obstacles, and executing missions. Humanoid robots must coordinate balance, locomotion, manipulation, and environmental awareness in real time.

Human-robot interaction represents another major application domain. Service robots, collaborative robots, and social robots must respond naturally to human actions, gestures, speech, and intentions. Humans expect immediate responses during interaction. Delays can make robotic behavior appear unnatural, reduce trust, and impair collaboration. Real-time responsiveness therefore plays a critical role in creating effective human-centered robotic systems.

The emergence of Embodied AI has expanded the scope of real-time behavior beyond conventional robotics. Future intelligent agents are expected to integrate perception, memory, reasoning, planning, learning, and action within unified architectures. Large multimodal models, world models, and vision-language-action systems increasingly participate in real-time decision-making processes. The challenge is no longer simply controlling machines but coordinating multiple layers of intelligence within strict temporal constraints.

From a systems perspective, real-time robot behavior can be viewed as the continuous orchestration of perception, cognition, and action. Every moment, the robot must observe the world, interpret observations, predict future conditions, select actions, execute movements, monitor outcomes, and adapt its behavior. This cycle repeats continuously throughout operation. The quality of behavior depends not only on individual algorithms but also on how effectively the entire system functions as an integrated whole.

Ultimately, Real-Time Robot Behavior represents the practical embodiment of intelligence in action. It is the capability that transforms algorithms into observable behavior and converts computational intelligence into physical autonomy. Within the Perception-Action Loop, it serves as the final stage where sensing, estimation, decision-making, control, and learning converge into coordinated real-world performance. As robotics continues to advance toward Embodied AI and Artificial General Intelligence, real-time behavior will remain one of the most critical requirements for creating autonomous systems that can operate safely, intelligently, and effectively in the real world.

---

# 02_05 실시간 로봇 행동 (Real-Time Robot Behavior)

## 한글 번역

Real-Time Robot Behavior는 Perception-Action Loop가 실제 로봇 시스템에서 구현되는 최종 단계이다. 센싱이 환경 정보를 제공하고, 상태 추정이 세계를 이해하게 하며, 행동 선택이 무엇을 할지 결정하고, 피드백 제어가 이를 정확하게 실행하며, 폐루프 학습이 지속적인 적응을 가능하게 한다면, 실시간 로봇 행동은 이러한 모든 기능을 하나의 연속적으로 동작하는 자율 시스템으로 통합한다. 즉, 인지가 행동이 되고, 지능이 실제 행동으로 나타나며, 계산이 물리적 상호작용으로 전환되는 단계이다. Embodied AI와 Robotics에서 실시간 행동은 체화 지능의 최종 구현 형태이며, 로봇이 얼마나 안전하고 효율적으로 현실 세계에서 동작할 수 있는지를 결정한다. 결국 자율 시스템의 가치는 알고리즘의 복잡성이 아니라 실제 환경에서 얼마나 신뢰성 있고 지능적인 행동을 수행할 수 있는지에 의해 평가된다.

실시간 행동의 개념은 로봇이 변화하는 환경과 동시에 상호작용해야 한다는 요구에서 시작된다. 오프라인 시스템은 시간 제약 없이 데이터를 처리할 수 있지만, 로봇은 지연이 발생하면 성능 저하나 안전 문제로 이어질 수 있다. 예를 들어 물류창고를 이동하는 AMR은 장애물을 발견했을 때 몇 초 동안 멈춰서 판단할 수 없다. 자율주행차는 교통 상황 변화에 즉각적으로 대응해야 한다. 휴머노이드 로봇은 균형을 유지하기 위해 수 밀리초 단위로 자세를 수정해야 한다. 따라서 실시간 시스템은 인지, 의사결정, 제어, 실행이 정해진 시간 내에 완료되어야 한다.

실시간 로봇 행동의 핵심은 지속적인 인지이다. 카메라, LiDAR, IMU, 힘 센서와 같은 장치들은 끊임없이 데이터를 생성한다. 로봇은 이러한 데이터를 실시간으로 처리하여 항상 최신 환경 정보를 유지해야 한다. 센서 데이터가 오래되거나 누락되면 잘못된 판단과 위험한 행동이 발생할 수 있다.

상태 추정은 센서 데이터를 의미 있는 세계 모델로 변환한다. 로봇은 자신의 위치, 자세, 속도, 주변 환경, 작업 상태를 지속적으로 추정해야 한다. 환경이 계속 변하기 때문에 상태 추정도 끊임없이 업데이트되어야 한다. 실시간 행동은 이러한 최신 상태 정보를 기반으로 이루어진다.

행동 선택은 현재 목표와 환경 조건을 고려하여 다음 행동을 결정하는 과정이다. 실시간 시스템에서는 의사결정의 품질과 속도 사이의 균형이 중요하다. 완벽한 결정을 늦게 내리는 것보다, 약간 덜 최적이더라도 즉시 내리는 결정이 더 가치 있을 수 있다. 따라서 실시간 행동은 효율적인 계획 알고리즘과 계층적 의사결정 구조를 필요로 한다.

제어 시스템은 선택된 행동을 실제 움직임으로 변환한다. 액추에이터는 명령을 실행하고, 피드백 제어기는 결과를 지속적으로 확인하며 오차를 수정한다. 이 과정은 초당 수백에서 수천 번 반복될 수 있다. 특히 드론, 자율주행차, 균형 로봇, 휴머노이드 로봇에서는 고주파 제어가 필수적이다.

실시간 행동은 센싱, 연산, 통신, 계획, 학습, 제어가 긴밀하게 결합된 다학제적 시스템이다. 각각의 모듈이 독립적으로 동작하는 것이 아니라 하나의 통합 아키텍처로 작동해야 한다. 인지는 의사결정에 영향을 주고, 의사결정은 행동을 생성하며, 행동은 환경을 변화시키고, 환경 변화는 다시 새로운 인지 정보를 생성한다.

시간 제약은 실시간 시스템의 가장 중요한 특징 중 하나이다. 실시간 시스템은 일반적으로 Hard Real-Time, Firm Real-Time, Soft Real-Time으로 구분된다. Hard Real-Time 시스템은 기한을 놓치는 것이 허용되지 않는다. 항공기 제어 시스템이나 안전 관련 자율주행 기능이 대표적이다. Firm Real-Time 시스템은 가끔 지연이 발생할 수 있지만 성능이 저하된다. Soft Real-Time 시스템은 응답성을 중요하게 여기지만 일부 지연을 허용한다.

지연 시간(Latency)은 실시간 행동의 핵심 지표이다. 이는 사건이 발생한 순간부터 시스템이 적절한 반응을 생성하기까지 걸리는 시간을 의미한다. 지연이 커지면 안정성이 떨어지고 안전성이 저하된다. 예를 들어 드론의 제어 응답이 늦어지면 비행 안정성이 무너질 수 있고, 자율주행차의 인지 지연은 충돌 위험을 증가시킬 수 있다.

실시간성을 유지하기 위해서는 높은 계산 효율성이 필요하다. 현대 로봇은 대규모 센서 데이터 처리, 위치 추정, 경로 계획, AI 추론, 제어 연산을 동시에 수행해야 한다. 이를 위해 GPU, Edge AI 가속기, FPGA, 실시간 프로세서 등이 활용된다. 또한 분산 컴퓨팅 구조를 통해 여러 연산 장치가 협력하여 작업을 수행한다.

통신 인프라도 실시간 행동에 중요한 영향을 미친다. 센서, 제어기, 액추에이터, 클라우드, 플릿 관리 시스템 간의 정보 전달이 지연되면 전체 시스템 성능이 저하될 수 있다. 따라서 시간 동기화, 저지연 네트워크, 결정론적 통신 프로토콜이 중요하게 사용된다.

최근에는 학습 기능이 실시간 행동에 직접 통합되고 있다. 과거에는 학습이 오프라인에서 이루어지고 실행은 온라인에서 수행되었다. 그러나 현대 Embodied AI 시스템은 온라인 학습, 적응 제어, 강화학습, 지속 학습을 통해 운영 중에도 행동을 수정할 수 있다. 다만 이러한 학습은 안전성과 응답성을 유지하면서 이루어져야 한다.

실시간 행동은 자율주행 분야에서 특히 중요하다. 이동 로봇은 장애물을 감지하고 위치를 추정하며 경로를 계획하고 이동을 수행하는 과정을 지속적으로 반복한다. 자율주행차는 더 높은 속도와 더 엄격한 안전 요구사항 아래에서 동일한 과정을 수행한다. 드론은 비행 안정성과 임무 수행을 동시에 유지해야 하며, 휴머노이드는 균형, 보행, 조작을 실시간으로 조정해야 한다.

인간-로봇 상호작용에서도 실시간 행동은 핵심 요소이다. 서비스 로봇과 협동 로봇은 사람의 말, 제스처, 행동에 즉시 반응해야 한다. 응답이 늦으면 부자연스럽게 보이고 신뢰가 감소할 수 있다. 따라서 자연스러운 상호작용을 위해서는 높은 수준의 실시간성이 요구된다.

Embodied AI의 발전은 실시간 행동의 범위를 더욱 확장시키고 있다. 미래의 지능형 에이전트는 인지, 기억, 추론, 계획, 학습, 행동을 하나의 통합 구조 안에서 수행할 것이다. 대규모 멀티모달 모델, 월드 모델, Vision-Language-Action 모델이 실시간 의사결정에 참여하게 되면서 문제는 단순한 제어를 넘어 여러 수준의 지능을 시간 제약 안에서 조정하는 방향으로 발전하고 있다.

시스템 관점에서 실시간 로봇 행동은 인지, 사고, 행동의 지속적인 조율 과정이다. 로봇은 매 순간 세상을 관찰하고, 이를 해석하며, 미래를 예측하고, 행동을 선택하고, 실행 결과를 평가하며, 필요할 경우 적응해야 한다. 이러한 순환이 끊임없이 반복되면서 자율성이 유지된다.

결국 Real-Time Robot Behavior는 지능이 실제 행동으로 구현되는 과정이다. 이는 알고리즘을 관찰 가능한 행동으로 전환하고, 계산 지능을 물리적 자율성으로 바꾸는 능력이다. Perception-Action Loop에서 실시간 행동은 센싱, 상태 추정, 의사결정, 제어, 학습이 하나로 통합되는 최종 단계이다. Embodied AI와 미래 AGI가 발전할수록 실시간 행동은 현실 세계에서 안전하고 효율적으로 동작하는 자율 시스템을 만드는 핵심 요소로 남게 될 것이다.
