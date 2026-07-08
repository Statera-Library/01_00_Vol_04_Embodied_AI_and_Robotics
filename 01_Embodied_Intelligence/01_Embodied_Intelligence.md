**Volume 04. Embodied AI and Robotics**


# Chapter 01. Embodied Intelligence

![](images/image1.png){width="7.268055555555556in" height="7.268055555555556in"}

## Overview of 01_Embodied_Intelligence

The **Embodied Intelligence** chapter serves as the conceptual foundation of embodied AI and robotics. While traditional artificial intelligence focuses primarily on computation, reasoning, and information processing in virtual environments, embodied intelligence emphasizes the idea that true intelligence emerges through the interaction between a physical body and the real world. This chapter introduces the core principles that distinguish embodied systems from purely software-based AI and explains why embodiment is increasingly viewed as a critical pathway toward Artificial General Intelligence (AGI).

The chapter begins with **Embodied Cognition**, which challenges the classical view that intelligence exists solely within the brain or computational core. Instead, cognition is presented as a distributed process involving perception, action, environmental interaction, and physical embodiment. Intelligence is not merely the manipulation of symbols or internal representations but is deeply influenced by the body through which an agent experiences the world. The structure, capabilities, and constraints of the body directly shape how knowledge is acquired and how decisions are made.

Building upon this foundation, **Sensorimotor Intelligence** explores the close relationship between sensing and acting. Intelligent behavior emerges through continuous loops of perception and action. Sensors provide information about the environment, while motor systems allow the agent to influence its surroundings. Through repeated interaction cycles, the agent gradually learns the consequences of its actions and develops increasingly sophisticated behavioral strategies. Sensorimotor intelligence transforms passive observation into active engagement with the world.

The next component, **Grounded Learning**, addresses one of the fundamental challenges in artificial intelligence: how abstract concepts acquire meaning. Grounded learning proposes that knowledge becomes meaningful only when connected to sensory experiences and physical interactions. Rather than learning solely from symbolic data or text corpora, embodied agents learn through direct experience. Concepts such as weight, balance, distance, texture, and force become grounded in real-world observations, creating richer and more robust representations of knowledge.

**Physical World Interaction** extends this idea by emphasizing that intelligence develops through participation in the physical environment. Real-world environments are dynamic, uncertain, and often unpredictable. Through interaction, agents learn about causality, physical dynamics, spatial relationships, and environmental constraints. Physical interaction transforms information into experience and experience into understanding. This process enables embodied systems to develop practical competence rather than merely theoretical knowledge.

The chapter then introduces **Adaptive Behavior**, a defining characteristic of intelligent agents operating in real-world environments. Adaptation allows an agent to modify its behavior in response to changing conditions, unexpected events, and new information. Rather than following fixed rules, adaptive systems continuously learn, update internal models, and improve performance over time. Adaptability provides robustness, resilience, and long-term autonomy, enabling agents to function effectively in open-world scenarios.

Finally, **Embodied Intelligence Architectures** integrate all previous concepts into a coherent system design. These architectures combine perception, memory, world modeling, reasoning, planning, control, learning, and action into a unified framework. Modern embodied architectures often include multimodal perception systems, foundation models, world models, reinforcement learning components, and feedback control loops. The objective is to create agents capable of perceiving, understanding, reasoning about, and acting within complex physical environments.

Taken together, the six sections form a progressive narrative. Embodied cognition explains why the body matters. Sensorimotor intelligence explains how perception and action interact. Grounded learning explains how meaning emerges from experience. Physical world interaction explains how knowledge is acquired through engagement with reality. Adaptive behavior explains how intelligence evolves over time. Embodied intelligence architectures explain how these components are integrated into practical systems. Collectively, they establish the theoretical and practical foundations for embodied AI, autonomous robots, humanoid systems, and future physical AGI.

---

# How 01_Embodied_Intelligence Connects to the Rest of the Universe of AI

Within the overall **Universe of AI** structure, the **Embodied Intelligence** chapter acts as a bridge between classical AI, modern foundation models, robotics, and future AGI research. It is one of the most important connecting layers in the entire knowledge architecture because it transforms intelligence from a purely computational phenomenon into a physical and interactive one.

The chapter is directly connected to **Volume 01: AI Foundations**. Concepts such as intelligence, learning, reasoning, knowledge representation, memory, and AGI provide the theoretical background upon which embodied intelligence is built. Topics like "What is Intelligence," "Machine Intelligence," "Reasoning and Inference," and "The Road to AGI" establish the intellectual framework that motivates the study of embodiment. Embodied intelligence can be viewed as the practical realization of many ideas introduced in the foundations volume.

It is also strongly linked to **Volume 02: Modern Deep Learning**. Sensorimotor intelligence relies on neural networks, representation learning, self-supervised learning, reinforcement learning, multimodal learning, and world models. Modern embodied systems use deep learning to interpret sensory information and generate actions. Techniques such as contrastive learning, reinforcement learning, and multimodal representation learning serve as the computational engines that enable embodied behavior.

The relationship with **Volume 03: LLM and Generative AI** is particularly important. Large Language Models, Vision-Language Models, Agentic AI, multimodal systems, memory architectures, and world models provide many of the cognitive capabilities required for embodied agents. However, LLMs alone lack physical grounding. Embodied intelligence extends these models by connecting language and reasoning capabilities to perception and action in the physical world. In this sense, embodied AI can be viewed as the convergence of foundation models and robotics.

Within **Volume 04: Embodied AI and Robotics**, the Embodied Intelligence chapter serves as the conceptual foundation for all subsequent topics. The Perception-Action Loop directly operationalizes sensorimotor intelligence. Robot Perception, SLAM, Computer Vision, Object Detection, Tracking, Segmentation, and 3D Vision provide the sensory systems required for embodiment. Path Planning and Robot Control transform decisions into actions. Reinforcement Learning for Robotics and World Models provide learning and predictive capabilities. Human-Robot Interaction, Robot Foundation Models, and Embodied AGI represent increasingly advanced manifestations of embodied intelligence principles.

The chapter also has deep connections to **Volume 05: AGI and ASI**. Topics such as world models, memory systems, autonomous agents, meta-learning, self-reflection, and causal reasoning all contribute to higher-level intelligence. Many researchers argue that AGI will require embodiment because genuine understanding emerges from interaction with reality. Embodied intelligence therefore serves as one of the most plausible pathways from current AI systems toward general intelligence.

Finally, Embodied Intelligence depends heavily on **Volume 06: AI Systems and Infrastructure**. Physical AI requires powerful computing platforms, edge AI hardware, real-time inference systems, distributed training infrastructures, robotics accelerators, and scalable deployment architectures. Without modern AI infrastructure, embodied systems would lack the computational resources needed for perception, learning, reasoning, and control.

From a systems perspective, Embodied Intelligence occupies the center of the entire AI universe. It receives theoretical foundations from AI science, computational capabilities from deep learning, cognitive abilities from foundation models, physical embodiment from robotics, higher-level goals from AGI research, and practical implementation support from AI infrastructure. It is therefore not merely another topic within robotics; it is the convergence point where nearly every major branch of artificial intelligence comes together. This central role explains why embodied intelligence is increasingly viewed as one of the most promising routes toward creating truly autonomous, adaptive, and general-purpose intelligent systems.

# 01_Embodied_Intelligence 개요

**체화형 지능(Embodied Intelligence)** 장은 체화형 AI와 로보틱스의 개념적 토대를 제공하는 핵심 장이다. 전통적인 인공지능이 주로 계산, 추론, 정보 처리에 초점을 맞추었다면, 체화형 지능은 진정한 지능이 물리적 신체와 실제 세계의 상호작용을 통해 형성된다는 관점을 제시한다. 이 장은 체화된 시스템이 순수 소프트웨어 기반 AI와 어떻게 다른지를 설명하며, 왜 체화(Embodiment)가 인공일반지능(AGI)으로 가는 중요한 경로로 주목받고 있는지를 소개한다.

이 장은 먼저 **체화된 인지(Embodied Cognition)** 를 다룬다. 이는 지능이 뇌나 계산 장치 내부에만 존재한다는 전통적인 관점을 넘어, 인지가 지각, 행동, 환경 상호작용, 그리고 물리적 신체가 결합된 과정임을 설명한다. 지능은 단순한 기호 조작이나 내부 표현의 계산 결과가 아니라, 세상을 경험하는 신체에 의해 형성되는 능력이다. 신체의 구조와 제약 조건은 지식 습득 방식과 의사결정 과정에 직접적인 영향을 준다.

다음으로 **감각운동 지능(Sensorimotor Intelligence)** 은 지각과 행동 사이의 밀접한 관계를 설명한다. 지능적 행동은 센서를 통한 인식과 행동 수행이 반복되는 순환 구조 속에서 나타난다. 센서는 환경 정보를 제공하고, 운동 시스템은 환경에 영향을 미친다. 이러한 상호작용이 반복되면서 에이전트는 자신의 행동이 어떤 결과를 만드는지를 학습하고 점차 정교한 행동 전략을 형성한다. 감각운동 지능은 단순한 관찰을 능동적인 환경 참여로 발전시키는 핵심 요소이다.

이어서 **그라운디드 학습(Grounded Learning)** 은 추상적 개념이 어떻게 실제 의미를 갖게 되는지를 설명한다. 그라운디드 학습은 지식이 감각 경험과 물리적 상호작용에 연결될 때 비로소 의미를 가진다고 본다. 텍스트나 기호만을 학습하는 것이 아니라 실제 경험을 통해 거리, 무게, 질감, 균형, 힘과 같은 개념을 이해하게 된다. 이러한 과정은 보다 풍부하고 현실에 기반한 지식 표현을 가능하게 한다.

**물리 세계 상호작용(Physical World Interaction)** 은 지능이 실제 환경과의 참여를 통해 발전한다는 점을 강조한다. 현실 세계는 끊임없이 변화하고 불확실성이 존재하며 예측이 어렵다. 에이전트는 환경과의 상호작용을 통해 인과관계, 물리 법칙, 공간 구조, 환경 제약을 학습한다. 물리적 상호작용은 단순한 정보를 경험으로 전환하고, 경험을 실제 이해로 발전시키는 역할을 한다.

그 다음 **적응 행동(Adaptive Behavior)** 은 실제 환경에서 동작하는 지능형 시스템의 핵심 특성을 설명한다. 적응 행동은 환경 변화, 예기치 못한 사건, 새로운 정보에 따라 행동을 수정하는 능력이다. 적응형 시스템은 고정된 규칙만 따르지 않고 지속적으로 학습하며 내부 모델을 개선한다. 이를 통해 장기적인 자율성, 강인성, 회복탄력성을 확보할 수 있다.

마지막으로 **체화형 지능 아키텍처(Embodied Intelligence Architectures)** 는 앞서 설명한 개념들을 하나의 통합 시스템으로 연결한다. 이러한 아키텍처는 지각, 기억, 세계 모델, 추론, 계획, 제어, 학습, 행동을 결합한다. 현대의 체화형 지능 아키텍처는 멀티모달 인식, 파운데이션 모델, 세계 모델, 강화학습, 피드백 제어 구조를 포함하며, 복잡한 물리 환경에서 인식하고 이해하고 행동할 수 있는 지능형 에이전트를 구현하는 것을 목표로 한다.

결국 이 여섯 개의 하위 장은 하나의 논리적 흐름을 형성한다. 체화된 인지는 왜 신체가 중요한지를 설명하고, 감각운동 지능은 지각과 행동의 연결을 설명한다. 그라운디드 학습은 경험이 의미를 만드는 과정을 설명하며, 물리 세계 상호작용은 현실 세계를 통한 학습을 설명한다. 적응 행동은 시간이 지나면서 지능이 발전하는 방식을 설명하고, 체화형 지능 아키텍처는 이러한 요소들을 실제 시스템으로 통합하는 방법을 제시한다. 이 전체 구조는 체화형 AI, 자율 로봇, 휴머노이드, 그리고 미래의 물리적 AGI를 이해하기 위한 이론적·실용적 기반을 제공한다.

---

# 01_Embodied_Intelligence가 전체 AI 구조와 연결되는 방식

전체 **Universe of AI** 구조에서 **Embodied Intelligence** 장은 전통적인 AI, 파운데이션 모델, 로보틱스, 그리고 AGI 연구를 연결하는 핵심 교량 역할을 한다. 이는 단순히 또 하나의 로봇 기술 분야가 아니라, 계산 중심의 지능을 실제 물리 세계 속 지능으로 확장하는 중심 축이다.

먼저 이 장은 **Volume 01: AI Foundations** 와 직접적으로 연결된다. 지능의 정의, 인간 지능과 기계 지능, 학습, 기억, 추론, 지식 표현, AGI 개념 등은 체화형 지능을 이해하기 위한 이론적 기반을 제공한다. 특히 「What is Intelligence」, 「Human vs Machine Intelligence」, 「Reasoning and Inference」, 「The Road to AGI」와 같은 장들은 체화형 지능이 왜 필요한지를 설명하는 철학적·과학적 배경이 된다.

또한 **Volume 02: Modern Deep Learning** 과도 밀접하게 연결된다. 감각운동 지능은 신경망, 표현학습, 자기지도학습, 강화학습, 멀티모달 학습, 세계 모델 등의 기술을 기반으로 구현된다. 체화형 시스템은 딥러닝을 통해 센서 데이터를 해석하고 행동을 생성한다. 따라서 딥러닝은 체화형 지능의 계산 엔진 역할을 수행한다.

**Volume 03: LLM and Generative AI** 와의 연결성도 매우 중요하다. LLM, VLM, 에이전트 AI, 메모리 시스템, 세계 모델은 체화형 에이전트의 고차원 인지 기능을 제공한다. 그러나 LLM 자체는 물리 세계와의 연결이 부족하다. 체화형 지능은 이러한 언어와 추론 능력을 실제 지각과 행동으로 연결함으로써 파운데이션 모델을 현실 세계로 확장한다. 즉, 체화형 AI는 파운데이션 모델과 로보틱스의 융합점이라고 볼 수 있다.

**Volume 04: Embodied AI and Robotics** 내부에서는 이 장이 전체의 출발점 역할을 한다. 이후 등장하는 지각-행동 루프, 로봇 인식, SLAM, 컴퓨터 비전, 객체 검출, 추적, 분할, 3D 비전은 모두 체화형 지능의 감각 기관을 구성한다. 경로 계획과 로봇 제어는 행동 생성 메커니즘을 제공하며, 강화학습과 세계 모델은 학습과 예측 능력을 담당한다. 인간-로봇 상호작용, 로봇 파운데이션 모델, 체화형 AGI는 이러한 원리들이 발전한 최종 형태라고 할 수 있다.

또한 **Volume 05: AGI and ASI** 와도 깊은 연관이 있다. 세계 모델, 기억 시스템, 자율 에이전트, 메타학습, 자기성찰, 인과추론 등은 모두 일반 지능의 핵심 요소들이다. 많은 연구자들은 진정한 AGI가 현실 세계와의 상호작용을 필요로 한다고 주장한다. 따라서 체화형 지능은 AGI 실현을 위한 가장 유력한 경로 중 하나로 평가받고 있다.

마지막으로 **Volume 06: AI Systems and Infrastructure** 는 체화형 지능을 실제로 구현하기 위한 기술적 기반을 제공한다. 물리 AI는 GPU, NPU, 엣지 AI 플랫폼, 실시간 추론 시스템, 분산 학습 인프라, 로봇 전용 컴퓨팅 시스템을 필요로 한다. 이러한 인프라 없이는 대규모 센서 데이터 처리와 실시간 의사결정이 불가능하다.

전체 AI 구조 관점에서 보면 **Embodied Intelligence는 AI 우주의 중심 허브(Hub)** 와 같은 위치를 차지한다. AI 기초 이론으로부터 개념적 기반을 받고, 딥러닝으로부터 학습 능력을 얻으며, 파운데이션 모델로부터 추론 능력을 확보하고, 로보틱스를 통해 물리적 신체를 가지게 되며, AGI 연구를 통해 장기적인 목표를 설정하고, AI 인프라를 통해 실제 구현이 가능해진다.

따라서 체화형 지능은 단순한 로봇 기술이 아니라 **AI 이론, 딥러닝, LLM, 로보틱스, AGI, 그리고 인프라 기술이 모두 만나는 융합 지점** 이다. 이러한 이유로 체화형 지능은 미래의 자율 로봇, 범용 인공지능, 그리고 궁극적인 체화형 AGI를 향한 가장 중요한 연구 분야 중 하나로 평가받고 있다.

##  

## 01.00 Embodied Cognition

![](images/image2.png){width="7.268055555555556in" height="7.268055555555556in"}

Embodied Cognition is one of the most influential concepts in modern cognitive science, embodied artificial intelligence, and robotics. It challenges the traditional view that intelligence exists solely within a brain or a computational system and instead argues that cognition emerges through the continuous interaction of the brain, body, and environment. According to this perspective, intelligence cannot be fully understood by examining internal reasoning processes alone. The physical body, sensory systems, motor capabilities, and surrounding environment all actively contribute to the formation of knowledge, understanding, and intelligent behavior. As a result, cognition is not merely something that happens inside a mind; it is a dynamic process distributed across an entire embodied system. This concept serves as the intellectual foundation of embodied intelligence and provides a new framework for understanding both biological and artificial agents.

For many decades, classical artificial intelligence and traditional cognitive science were heavily influenced by the computational theory of mind. In this view, the brain functions similarly to a computer that receives inputs, processes symbols according to rules, and produces outputs. Intelligence is therefore regarded primarily as information processing. While this perspective led to significant advances in symbolic AI, expert systems, and cognitive architectures, it also revealed important limitations. Systems built upon purely symbolic reasoning often struggled to handle uncertainty, adapt to new situations, or demonstrate common-sense understanding. They could manipulate symbols effectively but frequently lacked a meaningful connection to the physical world.

Embodied cognition emerged as an alternative perspective. Researchers observed that human intelligence develops through active engagement with the environment rather than through abstract reasoning alone. Infants learn by touching objects, crawling through spaces, manipulating tools, observing people, and exploring their surroundings. Concepts such as distance, weight, balance, texture, force, and causality are acquired through direct experience. The body is not merely a vehicle that carries the brain; it is an essential component of the cognitive process itself. Human understanding is shaped by the sensory and motor experiences accumulated throughout life.

One of the central principles of embodied cognition is that perception and action are inseparable. Traditional cognitive models often treat perception as an input stage and action as an output stage. Embodied cognition argues that these processes form a continuous loop. Perception guides action, and action generates new perceptions. Every movement changes what an agent perceives, and every perception influences future behavior. Intelligence emerges from this ongoing interaction rather than from isolated internal computation. This perception-action cycle is fundamental to how humans, animals, and intelligent robots learn and adapt.

The physical structure of the body plays a crucial role in shaping cognition. Different bodies create different possibilities for interaction with the environment. Humans possess hands capable of dexterous manipulation, binocular vision that supports depth perception, and locomotion systems optimized for navigating complex terrain. These physical capabilities influence how humans perceive the world and develop knowledge. Similarly, robots with different sensor configurations, actuator designs, and mobility systems will develop different forms of intelligence based on the experiences available to them. Cognition is therefore deeply connected to embodiment.

Embodied cognition also emphasizes the importance of environmental interaction. Intelligence is not contained entirely within an agent. Instead, cognitive processes often extend into the environment through the use of tools, external memory systems, social interactions, and environmental structures. A person using a notebook to record information effectively extends memory beyond the brain. A robot using environmental markers for navigation similarly incorporates external resources into its cognitive processes. This perspective is often described as situated cognition, where intelligence is shaped by the context in which it operates.

In robotics, embodied cognition provides a powerful framework for developing autonomous systems. Traditional robots often rely on predefined models and carefully structured environments. However, real-world environments are dynamic, uncertain, and continuously changing. Embodied robots learn by interacting with their surroundings. Through sensors such as cameras, LiDAR, tactile sensors, microphones, IMUs, and force sensors, robots gather information about the environment. Through movement and manipulation, they test hypotheses, generate feedback, and acquire experience. This interaction enables the development of grounded knowledge that is directly connected to physical reality.

Embodied cognition is closely related to the concept of grounded intelligence. Meaning emerges when abstract representations become associated with sensory experiences and physical actions. For example, the concept of "grasping" is not simply a symbolic definition. It includes knowledge about hand movements, object shapes, contact forces, tactile sensations, and successful task completion. A robot that learns grasping through repeated interaction develops a richer understanding than a system that only receives symbolic descriptions. Grounding transforms abstract information into actionable knowledge.

The rise of embodied AI has renewed interest in embodied cognition as researchers seek to move beyond purely digital intelligence. Large Language Models demonstrate remarkable reasoning and language capabilities, but they primarily learn from textual information. While they possess extensive knowledge about the world, they do not directly experience it. Embodied AI aims to connect language, perception, reasoning, and action within physical agents. By combining foundation models with robotic systems, researchers hope to create agents capable of understanding both symbolic information and physical reality.

Embodied cognition also contributes to the development of world models. Through continuous interaction, an agent learns predictive representations of its environment. It develops expectations about how objects move, how actions influence outcomes, and how physical systems behave. These internal models support planning, reasoning, and decision-making. Importantly, they are not learned solely from observation but from active participation in the world. Experience becomes the foundation of understanding.

Another significant implication of embodied cognition is its relevance to Artificial General Intelligence. Many researchers argue that genuine intelligence requires more than abstract reasoning. Human common sense, intuitive physics, social understanding, and practical problem-solving abilities emerge from embodied experiences accumulated over years of interaction with the world. If future AGI systems are to achieve similar capabilities, they may need physical or simulated embodiment that allows them to develop grounded knowledge through experience rather than through data alone.

Within the broader field of embodied AI and robotics, embodied cognition serves as the conceptual foundation upon which other topics are built. Sensorimotor intelligence expands the perception-action relationship. Grounded learning explains how meaning emerges from experience. Physical world interaction provides mechanisms for acquiring knowledge through action. Adaptive behavior enables agents to modify strategies based on feedback. Embodied intelligence architectures integrate these components into complete autonomous systems. Together, these concepts form a coherent framework for understanding intelligent behavior in physical agents.

As the field advances, embodied cognition is increasingly viewed as a critical step toward creating machines that truly understand and interact with the world. It shifts the focus of intelligence from passive information processing to active participation in reality. By emphasizing the role of the body, the environment, and continuous interaction, embodied cognition offers a more comprehensive view of intelligence that applies equally to humans, animals, robots, and future embodied AGI systems. It provides the theoretical foundation for a future in which intelligent machines learn not only by processing information but also by experiencing, exploring, and engaging with the world around them.

---

# 01_00 체화된 인지 (Embodied Cognition)

체화된 인지(Embodied Cognition)는 현대 인지과학, 체화형 인공지능, 그리고 로보틱스 분야에서 가장 영향력 있는 개념 중 하나이다. 이 이론은 지능이 단순히 두뇌나 계산 시스템 내부에 존재한다는 전통적인 관점을 넘어, 인지가 뇌와 신체, 그리고 환경의 지속적인 상호작용 속에서 형성된다고 주장한다. 이러한 관점에서 지능은 내부의 추론 과정만으로 설명될 수 없다. 신체의 구조, 감각기관, 운동 능력, 그리고 주변 환경이 모두 지식과 이해, 그리고 지능적 행동의 형성에 적극적으로 기여한다. 따라서 인지는 단순히 마음속에서 일어나는 현상이 아니라, 신체와 환경을 포함한 전체 시스템에 분산된 동적인 과정으로 이해된다. 체화된 인지는 체화형 지능의 철학적·과학적 기반을 제공하며, 생물학적 지능과 인공지능을 새롭게 이해할 수 있는 틀을 제시한다.

수십 년 동안 전통적인 인공지능과 고전 인지과학은 '마음의 계산 이론(Computational Theory of Mind)'에 큰 영향을 받아왔다. 이 관점에서는 두뇌를 입력을 받아 기호를 처리하고 결과를 출력하는 컴퓨터와 유사한 시스템으로 본다. 지능은 곧 정보 처리 능력으로 이해되었다. 이러한 접근은 전문가 시스템과 기호주의 AI, 다양한 인지 아키텍처의 발전을 이끌었지만 동시에 중요한 한계를 드러냈다. 순수한 기호 조작에 의존하는 시스템은 불확실한 환경에 적응하거나 상식적 이해를 보여주는 데 어려움을 겪었다. 즉, 기호를 처리할 수는 있었지만 현실 세계와의 의미 있는 연결이 부족했다.

체화된 인지는 이러한 한계를 극복하기 위한 새로운 시각으로 등장하였다. 연구자들은 인간의 지능이 추상적 사고만으로 형성되는 것이 아니라 실제 환경과의 적극적인 상호작용을 통해 발전한다는 사실에 주목하였다. 인간은 영유아 시기부터 물체를 만지고, 공간을 탐색하고, 도구를 사용하며, 사람들과 상호작용하면서 세상을 이해한다. 거리, 무게, 균형, 질감, 힘, 인과관계와 같은 개념은 직접적인 경험을 통해 습득된다. 신체는 단순히 뇌를 운반하는 수단이 아니라 인지 과정의 핵심 구성 요소이다. 인간의 이해와 지식은 평생에 걸쳐 축적된 감각과 운동 경험에 의해 형성된다.

체화된 인지의 핵심 원리 중 하나는 지각과 행동이 분리될 수 없다는 것이다. 전통적인 인지 모델은 지각을 입력 단계로, 행동을 출력 단계로 구분하였다. 그러나 체화된 인지는 두 과정이 하나의 연속적인 순환 구조를 형성한다고 본다. 지각은 행동을 유도하고, 행동은 새로운 지각을 생성한다. 모든 움직임은 새로운 관찰을 가능하게 하며, 모든 관찰은 이후 행동에 영향을 준다. 지능은 이러한 지속적인 상호작용 속에서 발생한다. 이러한 지각-행동 루프는 인간, 동물, 그리고 지능형 로봇이 학습하고 적응하는 근본 메커니즘이다.

신체의 물리적 구조 역시 인지 형성에 중요한 영향을 미친다. 서로 다른 신체는 서로 다른 방식의 환경 상호작용을 가능하게 한다. 인간은 정교한 손을 통해 물체를 조작하고, 양안 시각을 통해 깊이를 인식하며, 복잡한 지형을 이동할 수 있다. 이러한 물리적 능력은 인간이 세상을 이해하는 방식 자체를 결정한다. 마찬가지로 서로 다른 센서와 액추에이터, 이동 구조를 가진 로봇은 서로 다른 경험을 하게 되며, 그 결과 서로 다른 형태의 지능을 발전시키게 된다. 즉, 인지는 신체와 분리된 개념이 아니라 신체에 의해 형성되는 특성을 가진다.

체화된 인지는 환경과의 상호작용 또한 강조한다. 지능은 에이전트 내부에만 존재하는 것이 아니다. 도구 사용, 외부 기억 장치 활용, 사회적 상호작용, 환경 구조의 활용 등을 통해 인지 과정은 환경으로 확장될 수 있다. 사람이 메모장을 이용해 기억을 보조하는 것처럼, 로봇이 환경 표식을 활용하여 위치를 추정하는 것도 확장된 인지의 사례이다. 이러한 관점은 상황적 인지(Situated Cognition)라고도 불리며, 지능은 항상 특정 환경과 맥락 속에서 형성된다고 본다.

로보틱스 분야에서 체화된 인지는 자율 시스템 개발을 위한 강력한 프레임워크를 제공한다. 현실 세계는 불확실하고 끊임없이 변화한다. 따라서 로봇은 미리 정의된 모델만으로는 충분하지 않다. 카메라, LiDAR, 촉각 센서, 마이크, IMU, 힘 센서 등을 통해 환경을 인식하고, 이동과 조작을 통해 환경에 영향을 미치며, 그 결과를 다시 학습해야 한다. 이러한 과정에서 로봇은 현실 세계와 직접 연결된 지식을 형성하게 된다.

체화된 인지는 그라운디드 지능(Grounded Intelligence)과도 밀접하게 연결된다. 의미는 감각 경험과 행동 경험에 연결될 때 비로소 형성된다. 예를 들어 '잡기(Grasping)'라는 개념은 단순한 정의가 아니라 손의 움직임, 물체의 형태, 접촉력, 촉감, 작업 성공 여부와 같은 다양한 경험을 포함한다. 반복적인 상호작용을 통해 학습한 로봇은 단순한 기호적 설명만 받은 시스템보다 훨씬 풍부한 이해를 갖게 된다.

최근 체화형 AI의 발전은 체화된 인지에 대한 관심을 다시 높이고 있다. 대규모 언어 모델은 뛰어난 언어 능력과 추론 능력을 보여주지만, 실제 세계를 직접 경험하지는 않는다. 체화형 AI는 언어, 지각, 추론, 행동을 물리적 에이전트 안에서 통합함으로써 이러한 한계를 극복하려 한다. 이를 통해 현실 세계를 이해하고 상호작용할 수 있는 지능형 시스템을 개발하는 것이 목표이다.

또한 체화된 인지는 세계 모델(World Model)의 형성에도 중요한 역할을 한다. 에이전트는 환경과 상호작용하면서 물체의 움직임, 행동의 결과, 물리 법칙 등을 예측할 수 있는 내부 모델을 구축한다. 이러한 모델은 계획 수립과 의사결정을 지원하며, 단순한 관찰이 아니라 적극적인 경험을 통해 형성된다.

많은 연구자들은 진정한 AGI가 체화를 필요로 할 것이라고 주장한다. 인간의 상식, 직관적 물리 이해, 사회적 지능, 실용적 문제 해결 능력은 모두 물리 세계와의 오랜 상호작용 속에서 발전하였다. 미래의 AGI 역시 현실 또는 시뮬레이션 환경에서 직접 경험을 축적해야 할 가능성이 높다.

체화된 인지는 앞으로의 AI 연구 방향을 정보 처리 중심에서 현실 참여 중심으로 전환시킨다. 신체와 환경, 그리고 지속적인 상호작용의 중요성을 강조함으로써 인간과 동물, 로봇, 그리고 미래의 체화형 AGI를 하나의 통합된 관점에서 이해할 수 있게 해준다. 이는 미래 지능 시스템이 단순히 정보를 계산하는 수준을 넘어, 실제 세계를 경험하고 탐험하며 이해하는 존재로 발전하는 데 필요한 이론적 토대를 제공한다.

##  

## 01.01 Sensorimotor Intelligence

![](images/image3.png){width="7.268055555555556in" height="7.268055555555556in"}

Sensorimotor Intelligence is one of the fundamental pillars of embodied intelligence and serves as a bridge between perception and action. Unlike traditional artificial intelligence systems that process information in a largely passive manner, sensorimotor intelligence emerges through active interaction with the environment. It is based on the principle that intelligent behavior arises not only from observing the world but also from acting within it and learning from the consequences of those actions. In biological organisms, sensorimotor intelligence forms the basis of survival, adaptation, and learning. In embodied AI and robotics, it provides the foundation for autonomous behavior, environmental understanding, and real-world competence. Within the framework of embodied intelligence, sensorimotor intelligence represents the mechanism through which perception becomes action and action becomes knowledge.

The concept originates from developmental psychology, neuroscience, cognitive science, and robotics. Researchers have long observed that human infants develop intelligence through exploration rather than through explicit instruction. A child learns by looking, touching, grasping, crawling, walking, and manipulating objects. Every movement generates sensory feedback, and every sensory experience influences future movements. Through countless interaction cycles, the child gradually develops an understanding of space, objects, causality, balance, force, and social interaction. Intelligence emerges not from isolated reasoning but from continuous sensorimotor engagement with the environment.

At the core of sensorimotor intelligence lies the perception-action loop. An intelligent agent continuously observes its surroundings through sensors, processes incoming information, selects actions, and then evaluates the outcomes of those actions through new sensory observations. This cycle repeats continuously, allowing the agent to adapt to changing conditions and improve its behavior over time. Unlike open-loop systems that operate according to predetermined instructions, sensorimotor systems remain connected to the environment at all times. They continuously adjust their behavior based on real-time feedback.

Perception forms the first component of sensorimotor intelligence. Sensors provide information about both the environment and the internal state of the agent. In biological systems, perception is achieved through vision, hearing, touch, smell, proprioception, and vestibular sensing. In robotic systems, perception is provided through cameras, LiDAR sensors, radar, microphones, tactile sensors, force sensors, IMUs, GPS receivers, and various environmental monitoring devices. These sensing mechanisms allow an agent to build representations of its surroundings and estimate its own state within the world.

However, perception alone does not create intelligence. The second component of sensorimotor intelligence is action. Actions allow an agent to influence the environment and test its understanding of the world. Humans move their bodies, manipulate objects, communicate through gestures, and navigate through space. Robots perform similar functions through locomotion systems, robotic arms, grippers, manipulators, mobile platforms, and other actuators. Every action changes the environment in some way and generates new information that can be used for learning and decision-making.

A defining characteristic of sensorimotor intelligence is that actions are not merely outputs. Instead, actions serve as experiments that generate knowledge. When a robot pushes an object, grasps a tool, or navigates around an obstacle, it learns about physical properties, environmental constraints, and causal relationships. Actions actively shape future perceptions. In this way, intelligence becomes a process of exploration rather than passive observation.

Sensorimotor intelligence is deeply connected to learning. Reinforcement learning, imitation learning, active learning, self-supervised learning, and online learning all rely on the relationship between actions and sensory consequences. Through repeated interaction with the environment, an agent discovers which actions lead to desired outcomes and which actions should be avoided. Over time, successful behaviors are reinforced while ineffective behaviors are modified or discarded. This process allows intelligent systems to improve performance without requiring complete prior knowledge.

Another important aspect of sensorimotor intelligence is predictive capability. Intelligent agents do not simply react to sensory inputs; they anticipate future states. Through experience, an agent develops internal models that predict how the environment will respond to specific actions. For example, a person catching a ball predicts its future trajectory before it arrives. Similarly, a robot navigating a warehouse predicts how its movements will alter future sensor observations. These predictive models support planning, decision-making, and adaptive control.

Sensorimotor intelligence also contributes to the development of body awareness and self-modeling. An agent must understand not only its environment but also its own capabilities and limitations. Humans possess an internal sense of body position, movement, and balance known as proprioception. Robots similarly require models of their kinematics, dynamics, joint states, actuator limits, and physical dimensions. Accurate self-models enable efficient movement, safe operation, and effective interaction with the environment.

In robotics, sensorimotor intelligence is essential for autonomous navigation, object manipulation, human-robot interaction, industrial automation, service robotics, autonomous vehicles, drones, and humanoid systems. A mobile robot navigating a warehouse continuously processes sensor information, estimates its position, plans movements, avoids obstacles, and updates its actions based on environmental feedback. A humanoid robot maintaining balance while walking performs thousands of sensorimotor adjustments every second. These examples demonstrate how intelligence emerges through tightly coupled perception and action.

The emergence of embodied AI has significantly increased interest in sensorimotor intelligence. Traditional AI systems achieved remarkable success in pattern recognition and language understanding but often lacked the ability to interact effectively with the physical world. Modern embodied agents combine foundation models, multimodal perception systems, world models, and robotic control architectures to create integrated perception-action systems. Sensorimotor intelligence provides the operational layer that transforms high-level reasoning into physical behavior.

Sensorimotor intelligence is also closely related to world models. Through repeated interaction, an agent learns the dynamics of its environment and develops predictive representations of future states. These models allow the agent to simulate possible actions internally before executing them. Such predictive capabilities improve planning efficiency, reduce risk, and support more sophisticated forms of decision-making. The ability to imagine future outcomes before acting is considered one of the hallmarks of advanced intelligence.

As research progresses toward embodied AGI, sensorimotor intelligence is increasingly viewed as a necessary component of general intelligence. Human intelligence evolved through millions of years of physical interaction with the environment. Many aspects of common sense, intuitive physics, social understanding, and practical reasoning are grounded in sensorimotor experiences. Future intelligent machines may similarly require extensive interaction with physical or simulated environments to develop robust and transferable knowledge.

Within the broader architecture of embodied intelligence, sensorimotor intelligence acts as the operational engine that connects cognition to reality. Embodied cognition explains why intelligence is grounded in the body. Grounded learning explains how meaning emerges from experience. Physical world interaction provides opportunities for acquiring knowledge. Adaptive behavior enables continuous improvement. Sensorimotor intelligence integrates all these processes into a dynamic loop of perception, action, feedback, and learning. It transforms raw sensory information into purposeful behavior and enables intelligent agents to understand and act within the world.

---

# 01_01 감각운동 지능 (Sensorimotor Intelligence)

감각운동 지능(Sensorimotor Intelligence)은 체화형 지능의 가장 핵심적인 구성 요소 중 하나이며, 지각과 행동을 연결하는 다리 역할을 한다. 전통적인 인공지능 시스템이 주로 정보를 수동적으로 처리하는 방식에 의존했다면, 감각운동 지능은 환경과의 능동적인 상호작용을 통해 형성된다. 이 개념은 지능이 단순히 세상을 관찰하는 것만으로 생기는 것이 아니라, 실제로 행동하고 그 결과로부터 학습하는 과정에서 발생한다는 원리에 기반한다. 생물학적 존재에게 감각운동 지능은 생존과 적응, 학습의 기반이 되며, 체화형 AI와 로봇에게는 자율성, 환경 이해, 그리고 실제 세계에서의 문제 해결 능력을 제공한다. 체화형 지능의 관점에서 감각운동 지능은 지각을 행동으로, 행동을 지식으로 전환하는 핵심 메커니즘이다.

이 개념은 발달심리학, 신경과학, 인지과학, 그리고 로보틱스 분야에서 발전해 왔다. 연구자들은 인간의 지능이 명시적인 교육보다 탐색을 통해 발달한다는 사실을 발견하였다. 아이는 물체를 보고, 만지고, 잡고, 기어 다니고, 걷고, 조작하면서 세상을 배운다. 모든 움직임은 새로운 감각 정보를 생성하고, 모든 감각 경험은 이후 행동에 영향을 미친다. 이러한 수많은 상호작용의 반복을 통해 아이는 공간, 물체, 인과관계, 균형, 힘, 그리고 사회적 관계를 이해하게 된다. 즉, 지능은 고립된 추론 과정이 아니라 환경과의 지속적인 감각운동 상호작용 속에서 형성된다.

감각운동 지능의 핵심에는 지각-행동 루프(Perception-Action Loop)가 존재한다. 지능형 에이전트는 센서를 통해 환경을 관찰하고, 정보를 처리하며, 행동을 선택하고, 그 결과를 다시 감각적으로 평가한다. 이러한 순환 구조는 끊임없이 반복되며 에이전트가 변화하는 환경에 적응하고 성능을 향상시킬 수 있도록 한다. 미리 정의된 명령만 수행하는 개방형 시스템과 달리, 감각운동 시스템은 항상 환경과 연결되어 있으며 실시간 피드백을 기반으로 행동을 조정한다.

지각은 감각운동 지능의 첫 번째 요소이다. 센서는 환경과 에이전트 자신의 상태에 대한 정보를 제공한다. 인간은 시각, 청각, 촉각, 후각, 고유수용감각(Proprioception), 평형감각 등을 통해 세상을 인식한다. 로봇은 카메라, LiDAR, 레이더, 마이크, 촉각 센서, 힘 센서, IMU, GPS 등의 장치를 사용하여 주변 환경을 인식한다. 이러한 센서들은 환경을 이해하고 자신의 상태를 추정하는 기반이 된다.

그러나 지각만으로는 지능이 형성되지 않는다. 두 번째 요소는 행동(Action)이다. 행동은 에이전트가 환경에 영향을 미치고 자신의 이해를 검증할 수 있도록 한다. 인간은 이동하고, 물체를 조작하며, 제스처를 사용하고, 공간을 탐색한다. 로봇 역시 이동 플랫폼, 로봇 팔, 그리퍼, 액추에이터 등을 통해 환경과 상호작용한다. 모든 행동은 환경을 변화시키고 새로운 정보를 생성한다.

감각운동 지능의 중요한 특징은 행동이 단순한 출력이 아니라는 점이다. 행동은 지식을 생성하는 실험의 역할을 한다. 로봇이 물체를 밀거나, 도구를 잡거나, 장애물을 회피하는 과정에서 물리적 특성, 환경 제약, 인과관계를 학습하게 된다. 행동은 미래의 지각을 형성하며, 지능은 이러한 탐색 과정 속에서 발전한다.

감각운동 지능은 학습과도 깊이 연결되어 있다. 강화학습, 모방학습, 자기지도학습, 온라인 학습은 모두 행동과 감각 결과의 관계를 활용한다. 에이전트는 반복적인 상호작용을 통해 어떤 행동이 원하는 결과를 가져오는지 학습한다. 성공적인 행동은 강화되고 비효율적인 행동은 수정된다. 이러한 과정은 완전한 사전 지식 없이도 지속적인 성능 향상을 가능하게 한다.

또 다른 중요한 요소는 예측 능력이다. 지능형 에이전트는 단순히 현재의 감각 정보에 반응하는 것이 아니라 미래를 예측한다. 사람은 공을 잡을 때 공이 도착하기 전에 궤적을 예측한다. 마찬가지로 로봇은 이동 과정에서 자신의 행동이 미래의 센서 데이터에 어떤 영향을 줄지 예측한다. 이러한 내부 예측 모델은 계획 수립과 의사결정의 핵심이 된다.

감각운동 지능은 신체 인식과 자기 모델(Self-Model)의 형성에도 기여한다. 인간은 자신의 몸 위치와 움직임을 인식하는 고유수용감각을 가지고 있다. 로봇 역시 자신의 운동학 모델, 동역학 모델, 관절 상태, 액추에이터 한계, 물리적 크기를 이해해야 한다. 이러한 자기 이해는 효율적이고 안전한 행동을 가능하게 한다.

로보틱스 분야에서 감각운동 지능은 자율주행, 물체 조작, 인간-로봇 상호작용, 산업 자동화, 서비스 로봇, 드론, 휴머노이드 등에 필수적이다. 물류창고를 이동하는 로봇은 센서 데이터를 처리하고 위치를 추정하며 장애물을 회피하고 경로를 수정한다. 휴머노이드 로봇은 균형을 유지하기 위해 매 순간 수많은 감각운동 조정을 수행한다. 이러한 사례들은 지능이 지각과 행동의 결합 속에서 발생함을 보여준다.

최근 체화형 AI의 발전은 감각운동 지능의 중요성을 더욱 높이고 있다. 전통적인 AI가 패턴 인식과 언어 이해에서는 뛰어난 성과를 보였지만 실제 세계와의 상호작용에는 한계를 보였기 때문이다. 현대의 체화형 에이전트는 파운데이션 모델, 멀티모달 인식 시스템, 세계 모델, 로봇 제어 아키텍처를 결합하여 지각과 행동이 통합된 시스템을 구축한다. 감각운동 지능은 이러한 고차원적 추론을 실제 행동으로 변환하는 실행 계층 역할을 수행한다.

또한 감각운동 지능은 세계 모델(World Model)과도 밀접하게 연결된다. 반복적인 상호작용을 통해 에이전트는 환경의 동역학을 학습하고 미래 상태를 예측할 수 있는 내부 모델을 구축한다. 이러한 모델은 실제 행동을 수행하기 전에 여러 가능성을 시뮬레이션할 수 있도록 해주며, 계획 효율성과 의사결정 품질을 향상시킨다.

체화형 AGI를 향한 연구가 진행될수록 감각운동 지능은 일반 지능의 필수 요소로 인식되고 있다. 인간의 상식, 직관적 물리 이해, 사회적 인지, 실용적 문제 해결 능력은 모두 감각운동 경험에 기반한다. 미래의 지능형 기계 역시 물리적 또는 시뮬레이션 환경과의 광범위한 상호작용을 통해 이러한 능력을 습득해야 할 가능성이 높다.

체화형 지능의 전체 구조 속에서 감각운동 지능은 인지를 현실 세계와 연결하는 운영 엔진 역할을 한다. 체화된 인지가 신체의 중요성을 설명하고, 그라운디드 학습이 경험을 통한 의미 형성을 설명하며, 물리 세계 상호작용이 지식 획득의 기회를 제공하고, 적응 행동이 지속적인 개선을 가능하게 한다면, 감각운동 지능은 이 모든 요소를 지각, 행동, 피드백, 학습의 순환 구조로 통합한다. 이를 통해 감각 데이터는 목적 있는 행동으로 변환되고, 에이전트는 현실 세계를 이해하고 그 안에서 효과적으로 행동할 수 있게 된다.

##  

## 01.02 Grounded Learning

![](images/image4.png){width="7.268055555555556in" height="7.268055555555556in"}

Grounded Learning is one of the core principles of embodied intelligence and represents the process through which knowledge becomes meaningful by being connected to real-world experiences. Traditional artificial intelligence systems often learn from symbolic representations, structured datasets, text corpora, or mathematical abstractions. While these approaches can produce impressive performance in pattern recognition, reasoning, and language processing, they frequently struggle to develop genuine understanding of the concepts they manipulate. Grounded learning addresses this limitation by emphasizing that knowledge acquires meaning only when it is connected to perception, action, environmental interaction, and physical experience. In the context of embodied AI, grounded learning serves as the mechanism through which abstract information is transformed into practical understanding.

The origins of grounded learning can be traced to cognitive science, philosophy, developmental psychology, and linguistics. One of the central questions in these disciplines concerns how symbols acquire meaning. A dictionary may define a word using other words, but ultimately meaning cannot be explained through symbols alone. At some point, symbols must be connected to direct experience. Humans understand concepts such as heat, weight, hardness, danger, distance, and motion because they have encountered them through sensory and physical interactions with the world. The meaning of these concepts is grounded in experience rather than in abstract definitions.

Human development provides a powerful example of grounded learning. Infants are not born with explicit knowledge of objects, language, or physical laws. Instead, they learn through interaction. They touch objects, move their bodies, manipulate toys, observe people, and explore their surroundings. When a child learns the concept of a "ball," that concept becomes associated with visual appearance, tactile sensation, movement patterns, weight, shape, and social experiences. The word itself becomes meaningful because it is linked to a rich network of sensory and motor experiences. Grounded learning transforms symbols into lived understanding.

One of the major motivations behind grounded learning is the Symbol Grounding Problem. This problem highlights the difficulty of explaining how purely symbolic systems can understand the meaning of the symbols they process. A computer can manipulate words according to rules without understanding what those words represent. A language model may generate highly accurate descriptions of physical objects while lacking direct experience of those objects. Grounded learning proposes that genuine understanding requires a connection between internal representations and real-world interactions. Meaning emerges when symbols become associated with sensory observations, actions, and outcomes.

In embodied AI and robotics, grounded learning plays a central role because intelligent agents must operate in physical environments. Robots interact with objects, people, and environmental structures through sensing and action. Cameras provide visual information, LiDAR measures spatial geometry, tactile sensors detect contact, force sensors estimate interaction forces, and microphones capture auditory signals. Through repeated interaction with the environment, the robot learns how actions influence outcomes and how environmental conditions affect behavior. Knowledge becomes grounded because it is acquired through experience rather than through symbolic instruction alone.

Grounded learning is closely connected to sensorimotor intelligence. Every action performed by an agent generates sensory consequences. These consequences provide feedback that helps the agent understand causal relationships within the environment. A robot that repeatedly grasps objects learns not only how to move its gripper but also how object shape, texture, weight, and friction influence grasp success. Through experience, the robot develops grounded concepts that connect perception with action. This process enables more flexible and adaptive behavior than systems relying solely on predefined rules.

An important characteristic of grounded learning is its multimodal nature. Human understanding rarely depends on a single sensory channel. Concepts are formed through the integration of visual, auditory, tactile, proprioceptive, and contextual information. Similarly, embodied AI systems increasingly combine multiple sensing modalities to build richer representations of the world. A service robot may use cameras to identify an object, tactile sensors to confirm contact, microphones to interpret spoken instructions, and force sensors to ensure safe manipulation. Grounded learning integrates these diverse information sources into coherent knowledge structures.

Grounded learning also contributes to the development of world models. Through repeated interactions, an agent learns predictive relationships between actions and future states. It begins to understand how objects move, how physical systems behave, and how environmental conditions influence outcomes. These predictive models enable planning and decision-making because the agent can anticipate the consequences of actions before executing them. The resulting understanding is grounded in actual experience rather than purely theoretical assumptions.

Recent developments in foundation models have increased interest in grounded learning. Large Language Models possess extensive knowledge acquired from internet-scale datasets, yet they often lack direct physical experience. Researchers increasingly recognize that language alone may not be sufficient for achieving robust understanding of the world. Embodied AI seeks to address this limitation by connecting language models with perception and action systems. A robot that receives verbal instructions, observes its environment, manipulates objects, and evaluates outcomes develops a richer and more grounded understanding than a system operating exclusively in textual space.

Grounded learning is particularly important for generalization. Knowledge acquired through direct experience tends to transfer more effectively across tasks and environments. When a robot understands the underlying principles of grasping, balancing, or navigation, it can apply those principles to new situations that differ from its training data. Instead of memorizing specific examples, the agent learns fundamental relationships that govern the physical world. This capability is essential for operating in open-world environments where every possible situation cannot be anticipated in advance.

Another significant advantage of grounded learning is its contribution to common-sense reasoning. Many aspects of human common sense are rooted in everyday physical experiences. Humans intuitively understand that unsupported objects fall, that fragile objects break under excessive force, and that larger objects generally require greater effort to move. These forms of knowledge are difficult to encode explicitly but emerge naturally through interaction with the environment. Embodied agents that learn through grounded experiences may gradually acquire similar forms of practical understanding.

Grounded learning also supports lifelong learning. Because knowledge is continuously updated through experience, the agent can refine its understanding as it encounters new situations. Learning does not stop after training; instead, it continues throughout operation. This capability is particularly important for long-term autonomous systems that must function in changing and unpredictable environments. Continuous grounding allows knowledge to remain relevant and accurate as conditions evolve.

Within the broader framework of embodied intelligence, grounded learning acts as the bridge between perception and understanding. Embodied cognition explains why intelligence is linked to physical experience. Sensorimotor intelligence explains how perception and action interact. Physical world interaction provides opportunities for experience. Adaptive behavior enables adjustment based on feedback. Grounded learning transforms these experiences into meaningful knowledge. It is the process through which an agent develops representations that are connected to reality rather than isolated within abstract computation.

As embodied AI continues to advance, grounded learning is becoming increasingly recognized as a necessary component of intelligent systems. Future autonomous agents will not simply process information; they will develop understanding through interaction. By connecting symbols to perception, actions to consequences, and knowledge to experience, grounded learning provides a pathway toward machines capable of meaningful understanding, robust adaptation, and practical intelligence. It represents one of the foundational mechanisms through which embodied intelligence may ultimately evolve into embodied AGI.

---

# 01_02 그라운디드 학습 (Grounded Learning)

그라운디드 학습(Grounded Learning)은 체화형 지능의 핵심 원리 중 하나로, 지식이 실제 세계의 경험과 연결될 때 비로소 의미를 갖게 된다는 개념을 설명한다. 전통적인 인공지능 시스템은 주로 기호 표현, 구조화된 데이터셋, 텍스트 코퍼스, 또는 수학적 추상화에 기반하여 학습한다. 이러한 방식은 패턴 인식, 추론, 언어 처리에서 뛰어난 성과를 보여주지만, 개념에 대한 진정한 이해를 형성하는 데에는 한계를 가진다. 그라운디드 학습은 이러한 문제를 해결하기 위해 지식이 지각, 행동, 환경 상호작용, 물리적 경험과 연결되어야 한다고 주장한다. 체화형 AI의 관점에서 그라운디드 학습은 추상적인 정보를 실제적인 이해로 전환하는 핵심 메커니즘이다.

그라운디드 학습의 개념은 인지과학, 철학, 발달심리학, 언어학에서 발전해 왔다. 이들 분야의 중요한 질문 중 하나는 기호가 어떻게 의미를 갖게 되는가이다. 사전은 단어를 다른 단어로 설명할 수 있지만, 결국 의미는 기호만으로 설명될 수 없다. 어느 시점에서는 실제 경험과 연결되어야 한다. 인간이 열, 무게, 단단함, 위험, 거리, 운동과 같은 개념을 이해하는 이유는 그것들을 직접 경험했기 때문이다. 이러한 개념의 의미는 추상적 정의가 아니라 실제 경험에 기반하여 형성된다.

인간의 발달 과정은 그라운디드 학습의 대표적인 사례이다. 아이들은 처음부터 물체나 언어, 물리 법칙에 대한 명확한 지식을 가지고 태어나지 않는다. 대신 주변 환경과 상호작용하면서 학습한다. 물체를 만지고, 몸을 움직이고, 장난감을 조작하고, 사람들을 관찰하면서 세상을 이해하게 된다. 예를 들어 아이가 '공(ball)'이라는 개념을 배우면, 그것은 공의 모양, 색상, 촉감, 무게, 굴러가는 움직임, 그리고 다른 사람과 놀이를 하는 경험과 연결된다. 단어는 단순한 기호가 아니라 풍부한 감각과 운동 경험의 네트워크와 결합된 의미 있는 개념이 된다. 그라운디드 학습은 기호를 실제 이해로 전환하는 과정이다.

그라운디드 학습이 중요한 이유 중 하나는 기호 그라운딩 문제(Symbol Grounding Problem)를 해결하기 위해서이다. 순수한 기호 시스템은 자신이 다루는 기호의 의미를 실제로 이해하지 못한다. 컴퓨터는 규칙에 따라 단어를 조작할 수 있지만, 그 단어가 현실 세계에서 무엇을 의미하는지는 알지 못한다. 대규모 언어 모델 역시 물체에 대한 정확한 설명을 생성할 수 있지만, 실제 물체를 경험하지는 못한다. 그라운디드 학습은 의미가 감각 경험, 행동, 그리고 결과와 연결될 때 형성된다고 본다. 즉, 진정한 이해는 현실 세계와의 상호작용을 필요로 한다.

체화형 AI와 로보틱스에서 그라운디드 학습은 매우 중요한 역할을 수행한다. 로봇은 물체, 사람, 환경 구조물과 직접 상호작용한다. 카메라는 시각 정보를 제공하고, LiDAR는 공간 구조를 측정하며, 촉각 센서는 접촉을 감지하고, 힘 센서는 상호작용 힘을 측정하며, 마이크는 음향 정보를 수집한다. 로봇은 반복적인 경험을 통해 행동이 어떤 결과를 만드는지 학습한다. 이러한 과정에서 지식은 단순한 기호가 아니라 경험에 기반한 실제적 의미를 갖게 된다.

그라운디드 학습은 감각운동 지능과도 밀접하게 연결된다. 모든 행동은 새로운 감각 결과를 생성한다. 이러한 결과는 환경의 인과관계를 이해하는 데 중요한 피드백을 제공한다. 예를 들어 로봇이 다양한 물체를 반복적으로 잡아보면 물체의 형태, 재질, 무게, 마찰 특성이 잡기 성공률에 어떤 영향을 미치는지를 학습하게 된다. 이 과정에서 로봇은 지각과 행동을 연결하는 그라운디드 개념을 형성한다.

그라운디드 학습의 중요한 특징은 멀티모달(Multimodal) 특성이다. 인간은 하나의 감각만으로 세상을 이해하지 않는다. 시각, 청각, 촉각, 고유수용감각, 상황적 정보가 결합되어 개념이 형성된다. 체화형 AI 역시 다양한 센서를 통합하여 더욱 풍부한 세계 표현을 구축한다. 예를 들어 서비스 로봇은 카메라로 물체를 인식하고, 촉각 센서로 접촉을 확인하며, 마이크로 음성 명령을 이해하고, 힘 센서로 안전한 조작을 수행할 수 있다. 이러한 다양한 정보가 통합될 때 보다 깊이 있는 이해가 가능해진다.

그라운디드 학습은 세계 모델(World Model)의 형성에도 기여한다. 에이전트는 반복적인 상호작용을 통해 행동과 미래 상태 사이의 관계를 학습한다. 물체의 움직임, 물리 법칙, 환경 조건의 영향을 이해하면서 예측 모델을 구축한다. 이러한 모델은 행동을 실행하기 전에 결과를 예측할 수 있도록 하며, 계획 수립과 의사결정을 지원한다. 이 과정에서 형성된 지식은 실제 경험에 기반하므로 현실성과 신뢰성이 높다.

최근 파운데이션 모델의 발전은 그라운디드 학습에 대한 관심을 더욱 높이고 있다. 대규모 언어 모델은 방대한 텍스트 데이터로부터 지식을 학습하지만, 물리적 경험은 부족하다. 따라서 연구자들은 언어만으로는 완전한 이해를 달성하기 어렵다고 보고 있다. 체화형 AI는 언어 모델을 지각과 행동 시스템과 결합하여 이러한 한계를 극복하려고 한다. 로봇이 언어 명령을 받고, 환경을 관찰하며, 물체를 조작하고, 결과를 평가하는 과정은 단순한 텍스트 학습보다 훨씬 풍부한 이해를 제공한다.

그라운디드 학습은 일반화 능력 향상에도 매우 중요하다. 경험을 통해 학습한 지식은 새로운 상황에도 적용될 수 있다. 로봇이 물체를 잡는 원리를 이해하면 처음 보는 물체도 성공적으로 조작할 가능성이 높아진다. 이는 단순히 예제를 암기하는 것이 아니라 물리 세계의 근본 원리를 학습하기 때문이다. 이러한 일반화 능력은 개방형 환경(Open World Environment)에서 동작하는 자율 시스템에 필수적이다.

또한 그라운디드 학습은 상식(Common Sense)의 형성에도 기여한다. 인간은 경험을 통해 물체가 떨어진다거나, 깨지기 쉬운 물체는 조심히 다뤄야 한다거나, 무거운 물체는 더 큰 힘이 필요하다는 사실을 자연스럽게 이해한다. 이러한 지식은 명시적으로 프로그래밍하기 어렵지만 경험을 통해 자연스럽게 형성된다. 체화형 에이전트 역시 지속적인 상호작용을 통해 이러한 실용적 이해를 습득할 수 있다.

그라운디드 학습은 평생학습(Lifelong Learning)을 가능하게 한다. 경험을 통해 지식이 지속적으로 업데이트되기 때문에 학습은 훈련 단계에서 끝나지 않는다. 새로운 환경과 상황을 경험할 때마다 이해가 개선된다. 이는 변화하는 현실 환경에서 장기간 운영되어야 하는 자율 시스템에 매우 중요한 특성이다.

체화형 지능의 전체 구조 속에서 그라운디드 학습은 지각과 이해를 연결하는 다리 역할을 한다. 체화된 인지는 지능이 왜 신체와 연결되는지를 설명하고, 감각운동 지능은 지각과 행동의 관계를 설명하며, 물리 세계 상호작용은 경험의 기회를 제공하고, 적응 행동은 피드백 기반의 개선을 가능하게 한다. 그라운디드 학습은 이러한 경험을 의미 있는 지식으로 변환한다. 즉, 현실 세계와 연결된 표현을 형성하는 핵심 과정이다.

체화형 AI가 발전할수록 그라운디드 학습은 지능 시스템의 필수 요소로 인식되고 있다. 미래의 자율 에이전트는 단순히 정보를 처리하는 존재가 아니라, 상호작용을 통해 이해를 형성하는 존재가 될 것이다. 기호를 지각과 연결하고, 행동을 결과와 연결하며, 지식을 경험과 연결하는 그라운디드 학습은 의미 있는 이해와 강인한 적응 능력, 그리고 실질적인 지능을 구현하는 핵심 경로가 될 것이다. 이는 궁극적으로 체화형 AGI를 향한 중요한 기반이 될 것으로 기대된다.

##  

## 01.03 Physical World Interaction

![](images/image5.png){width="7.268055555555556in" height="7.268055555555556in"}

Physical World Interaction is one of the defining characteristics of embodied intelligence and represents the process through which an intelligent agent perceives, influences, learns from, and adapts to the real world. While traditional artificial intelligence systems often operate within digital environments and process information without direct physical engagement, embodied agents acquire intelligence through active participation in their surroundings. Physical world interaction transforms intelligence from a purely computational activity into a dynamic process of perception, action, feedback, and learning. It is through this interaction that an agent develops practical knowledge, understands environmental dynamics, and gains the ability to operate effectively in complex real-world situations. Within the broader framework of embodied AI, physical world interaction serves as the bridge between internal cognition and external reality.

All biological intelligence emerges through interaction with the physical environment. Humans, animals, and even simple organisms continuously sense changes in their surroundings and respond through actions. These interactions allow them to find food, avoid danger, navigate unfamiliar environments, communicate with others, and achieve goals necessary for survival. Intelligence does not emerge in isolation but through continuous engagement with the world. Human cognitive development, for example, depends heavily on exploration and interaction. Infants learn about gravity by dropping objects, about texture by touching surfaces, and about causality by observing the consequences of their actions. The physical world acts as both a teacher and a source of information.

Physical world interaction begins with perception. An intelligent agent must first observe and interpret its environment. In biological systems, perception is achieved through vision, hearing, touch, smell, taste, proprioception, and vestibular sensing. In robotic systems, perception is accomplished through cameras, LiDAR sensors, radar systems, microphones, tactile sensors, force sensors, inertial measurement units, GPS receivers, thermal cameras, and many other sensing technologies. These sensors provide information about objects, people, terrain, environmental conditions, spatial relationships, and the agent\'s own state. Perception creates a representation of the world that serves as the foundation for decision-making and action.

However, perception alone is insufficient for intelligence. The second component of physical world interaction is action. Actions allow an agent to influence the environment and test its understanding of reality. Humans walk, manipulate objects, communicate through speech and gestures, and modify their surroundings. Robots perform similar functions through locomotion systems, robotic arms, grippers, manipulators, drones, mobile platforms, and other actuators. Every action changes the state of the environment and generates new sensory information. Through this process, agents learn how the world responds to their behavior.

One of the most important characteristics of physical world interaction is the existence of causality. Actions produce consequences, and understanding these cause-and-effect relationships is fundamental to intelligence. When a person pushes a door, the door opens. When a robot grasps an object, the object\'s position changes. Through repeated interactions, agents develop internal models that link actions with outcomes. These models allow them to predict future events and make more effective decisions. Physical interaction therefore serves as the foundation for causal learning and practical reasoning.

Real-world environments are inherently uncertain and dynamic. Unlike simulated environments where conditions are often controlled and predictable, physical environments contain noise, disturbances, unexpected events, and incomplete information. Lighting conditions change, weather varies, objects move unpredictably, and sensor measurements contain errors. Successful interaction therefore requires robustness and adaptability. Intelligent agents must continuously update their understanding of the world and modify their behavior when circumstances change. Physical world interaction exposes agents to this uncertainty and provides the experiences necessary to learn how to handle it.

A central feature of physical interaction is the perception-action loop. An agent perceives the environment, selects an action, executes that action, observes the resulting consequences, and updates its understanding based on feedback. This cycle repeats continuously throughout operation. The loop creates a closed feedback system that enables learning and adaptation. Unlike open-loop systems that execute predefined commands regardless of outcomes, embodied agents remain tightly connected to their environment through continuous sensing and feedback. Intelligence emerges from this ongoing interaction rather than from isolated computation.

Physical world interaction is particularly important for developing grounded knowledge. Concepts acquire meaning when they become associated with sensory experiences and physical actions. For example, the concept of "heavy" is not merely a word or numerical value. It is connected to experiences of lifting objects, applying force, feeling resistance, and observing movement. Similarly, a robot learns the meaning of object properties through direct interaction rather than symbolic description alone. Grounded knowledge allows intelligent agents to connect abstract representations with real-world experiences.

Manipulation represents one of the most challenging forms of physical interaction. Humans perform manipulation tasks effortlessly, yet these tasks require sophisticated coordination among perception, planning, force control, and motor execution. A person picking up a fragile glass automatically adjusts grip force to prevent slipping or breaking. For robots, achieving similar capabilities requires detailed understanding of object geometry, material properties, contact dynamics, and environmental conditions. Manipulation therefore provides an excellent example of how intelligence emerges through physical interaction.

Navigation is another critical aspect of physical world interaction. Intelligent agents must move through environments while avoiding obstacles, identifying landmarks, estimating positions, and achieving goals. Humans perform navigation using vision, memory, spatial reasoning, and environmental cues. Robots rely on technologies such as SLAM, localization algorithms, path planning systems, and sensor fusion. Through navigation, agents learn spatial relationships and build representations of the environments they inhabit.

Physical interaction also plays a vital role in social intelligence. Humans learn social behavior through face-to-face interaction, observation, communication, and cooperation. Embodied agents operating in human environments must similarly understand gestures, body language, speech, social norms, and collaborative behaviors. Physical interaction with people provides essential information that cannot be obtained from textual data alone. Human-robot interaction therefore represents an important domain of embodied intelligence research.

The emergence of embodied AI has greatly increased interest in physical world interaction. Modern foundation models demonstrate remarkable abilities in language understanding, reasoning, and knowledge retrieval. However, these systems often lack direct experience with the physical world. Embodied AI seeks to address this limitation by integrating language, perception, reasoning, and action within robotic systems. Through interaction, robots can connect symbolic knowledge with real-world experiences and develop richer forms of understanding.

Physical world interaction is also fundamental to world model development. By interacting with the environment, agents learn predictive representations of physical dynamics. They discover how objects move, how forces influence outcomes, and how actions alter future states. These predictive models enable planning, simulation, and decision-making. Rather than reacting only to immediate sensory inputs, intelligent agents can anticipate future events and choose actions that maximize long-term success.

As embodied intelligence evolves toward more advanced forms of autonomy, physical world interaction becomes increasingly important. Future intelligent systems will not merely process information but actively participate in the world. They will explore environments, manipulate objects, collaborate with humans, and learn continuously from experience. Physical interaction transforms raw sensory data into knowledge, knowledge into understanding, and understanding into intelligent behavior. It provides the experiential foundation upon which adaptive, autonomous, and general-purpose intelligence can be built.

Within the architecture of embodied intelligence, physical world interaction connects embodied cognition, sensorimotor intelligence, grounded learning, adaptive behavior, and world modeling into a unified system. Embodied cognition explains why interaction matters. Sensorimotor intelligence provides the mechanisms for perception and action. Grounded learning transforms experiences into meaningful knowledge. Adaptive behavior enables improvement through feedback. Together, these components create intelligent agents capable of understanding and operating effectively within the complexity of the real world. Physical world interaction is therefore not simply a capability of embodied AI; it is one of the primary mechanisms through which intelligence itself emerges.

---

# 01_03 물리 세계 상호작용 (Physical World Interaction)

물리 세계 상호작용(Physical World Interaction)은 체화형 지능을 정의하는 가장 중요한 특성 중 하나이며, 지능형 에이전트가 실제 세계를 인식하고, 환경에 영향을 주며, 경험을 통해 학습하고, 변화에 적응하는 과정을 의미한다. 전통적인 인공지능 시스템이 디지털 환경 안에서 정보를 처리하는 데 집중했다면, 체화형 에이전트는 실제 환경에 적극적으로 참여하면서 지능을 형성한다. 물리 세계 상호작용은 지능을 단순한 계산 과정이 아니라 지각, 행동, 피드백, 학습이 반복되는 동적인 과정으로 전환시킨다. 에이전트는 이러한 상호작용을 통해 실질적인 지식을 획득하고 환경의 동역학을 이해하며 복잡한 현실 문제를 해결할 수 있는 능력을 발전시킨다. 체화형 AI의 관점에서 물리 세계 상호작용은 내부 인지와 외부 현실을 연결하는 핵심 다리 역할을 수행한다.

모든 생물학적 지능은 물리 환경과의 상호작용을 통해 형성된다. 인간과 동물, 그리고 단순한 생명체조차 주변 환경의 변화를 감지하고 행동으로 반응한다. 이러한 과정은 먹이를 찾고, 위험을 회피하며, 새로운 공간을 탐색하고, 다른 개체와 협력할 수 있게 한다. 지능은 고립된 상태에서 발생하는 것이 아니라 환경과의 지속적인 참여를 통해 발전한다. 인간의 인지 발달 역시 탐색과 경험에 크게 의존한다. 아이들은 물체를 떨어뜨리며 중력을 배우고, 표면을 만지며 질감을 이해하며, 행동의 결과를 관찰하면서 인과관계를 학습한다. 물리 세계는 지식을 제공하는 교사이자 경험의 원천이 된다.

물리 세계 상호작용의 출발점은 지각(Perception)이다. 지능형 에이전트는 먼저 환경을 관찰하고 해석해야 한다. 인간은 시각, 청각, 촉각, 후각, 미각, 고유수용감각, 평형감각 등을 통해 세상을 인식한다. 로봇은 카메라, LiDAR, 레이더, 마이크, 촉각 센서, 힘 센서, IMU, GPS, 열화상 카메라 등의 장치를 활용한다. 이러한 센서들은 물체, 사람, 지형, 환경 조건, 공간 구조, 그리고 로봇 자신의 상태에 대한 정보를 제공한다. 지각은 의사결정과 행동의 기초가 되는 세계 모델을 형성한다.

그러나 지각만으로는 충분하지 않다. 두 번째 요소는 행동(Action)이다. 행동은 에이전트가 환경에 영향을 미치고 자신의 이해를 검증할 수 있도록 한다. 인간은 걷고, 물체를 조작하며, 언어와 제스처로 의사소통하고, 환경을 변화시킨다. 로봇 역시 이동 플랫폼, 로봇 팔, 그리퍼, 드론, 액추에이터 등을 이용하여 환경과 상호작용한다. 모든 행동은 환경의 상태를 변화시키며 새로운 감각 정보를 생성한다. 이러한 과정에서 에이전트는 세상이 자신의 행동에 어떻게 반응하는지를 학습하게 된다.

물리 세계 상호작용의 가장 중요한 특징 중 하나는 인과관계(Causality)의 존재이다. 행동은 결과를 만들어내며, 이러한 원인과 결과의 관계를 이해하는 것이 지능의 핵심이다. 사람이 문을 밀면 문이 열리고, 로봇이 물체를 잡으면 위치가 변한다. 반복적인 경험을 통해 에이전트는 행동과 결과를 연결하는 내부 모델을 형성한다. 이러한 모델은 미래를 예측하고 더 나은 결정을 내리는 기반이 된다.

현실 세계는 본질적으로 불확실하고 동적이다. 시뮬레이션 환경과 달리 실제 환경에는 노이즈, 예외 상황, 외란, 불완전한 정보가 존재한다. 조명은 변하고, 날씨는 달라지며, 물체는 예상치 못한 방식으로 움직이고, 센서 데이터에는 오차가 포함된다. 따라서 성공적인 상호작용을 위해서는 강인성과 적응성이 필요하다. 지능형 에이전트는 변화하는 상황에 맞추어 세계에 대한 이해를 업데이트하고 행동을 수정해야 한다. 물리 세계 상호작용은 이러한 불확실성을 경험하게 하며, 이를 극복하는 방법을 학습하도록 만든다.

물리 세계 상호작용의 핵심 구조는 지각-행동 루프이다. 에이전트는 환경을 관찰하고, 행동을 선택하며, 행동을 실행하고, 결과를 관찰한 뒤 피드백을 통해 이해를 수정한다. 이러한 순환 구조는 끊임없이 반복된다. 이를 통해 에이전트는 환경과 지속적으로 연결되며 학습과 적응을 수행한다. 지능은 단순한 내부 계산이 아니라 이러한 반복적인 상호작용 속에서 형성된다.

물리 세계 상호작용은 그라운디드 지식의 형성에도 중요하다. 개념은 감각 경험과 행동 경험에 연결될 때 의미를 갖는다. 예를 들어 '무겁다'는 단순한 숫자가 아니라 물체를 들어 올리고 힘을 가하며 저항을 느끼는 경험과 연결된다. 로봇 역시 실제 경험을 통해 물체의 특성을 이해하게 된다. 이러한 그라운디드 지식은 추상적 개념을 현실과 연결해준다.

조작(Manipulation)은 물리 세계 상호작용의 가장 어려운 형태 중 하나이다. 인간은 쉽게 수행하지만, 실제로는 지각, 계획, 힘 제어, 운동 실행이 복합적으로 결합된 고난도 작업이다. 예를 들어 사람이 유리컵을 잡을 때는 미끄러지지 않으면서도 깨지지 않을 정도의 힘을 자동으로 조절한다. 로봇이 이러한 능력을 갖추기 위해서는 물체의 형태, 재질, 접촉 동역학, 환경 조건을 이해해야 한다.

이동과 항법(Navigation) 역시 중요한 상호작용 영역이다. 인간은 시각과 기억, 공간 추론을 이용하여 목적지로 이동한다. 로봇은 SLAM, 위치 추정, 경로 계획, 센서 융합 기술을 활용한다. 이동 과정에서 에이전트는 공간 구조를 이해하고 환경 지도를 구축하게 된다.

물리 세계 상호작용은 사회적 지능의 형성에도 중요하다. 인간은 직접적인 상호작용을 통해 사회 규범과 협력 행동을 배운다. 인간 환경에서 동작하는 로봇 역시 제스처, 표정, 음성, 사회적 규칙을 이해해야 한다. 이러한 정보는 텍스트 데이터만으로는 충분히 학습할 수 없으며 실제 상호작용을 필요로 한다.

최근 체화형 AI의 발전은 물리 세계 상호작용의 중요성을 더욱 강조하고 있다. 대규모 언어 모델은 뛰어난 언어 능력을 보여주지만 실제 세계 경험은 부족하다. 체화형 AI는 언어, 지각, 추론, 행동을 통합함으로써 이러한 한계를 극복하려고 한다. 이를 통해 로봇은 기호적 지식을 현실 경험과 연결할 수 있게 된다.

물리 세계 상호작용은 세계 모델(World Model)의 형성에도 필수적이다. 에이전트는 환경과 상호작용하면서 물리 법칙과 동역학을 학습한다. 물체의 움직임, 힘의 영향, 행동의 결과를 이해함으로써 미래 상태를 예측할 수 있는 내부 모델을 구축한다. 이러한 모델은 계획 수립과 시뮬레이션, 의사결정을 가능하게 한다.

체화형 지능이 더욱 발전할수록 물리 세계 상호작용의 중요성은 커질 것이다. 미래의 지능형 시스템은 단순히 정보를 처리하는 존재가 아니라 실제 세계에 적극적으로 참여하는 존재가 될 것이다. 탐색하고, 조작하고, 인간과 협력하며, 경험을 통해 지속적으로 학습하게 될 것이다. 물리 세계 상호작용은 감각 데이터를 지식으로, 지식을 이해로, 이해를 지능적 행동으로 전환하는 핵심 메커니즘이다.

체화형 지능의 전체 구조 속에서 물리 세계 상호작용은 체화된 인지, 감각운동 지능, 그라운디드 학습, 적응 행동, 세계 모델을 하나로 연결한다. 체화된 인지는 왜 상호작용이 중요한지를 설명하고, 감각운동 지능은 지각과 행동의 메커니즘을 제공하며, 그라운디드 학습은 경험을 의미 있는 지식으로 변환하고, 적응 행동은 피드백 기반의 개선을 가능하게 한다. 이러한 요소들이 결합될 때 에이전트는 현실 세계를 이해하고 효과적으로 행동할 수 있게 된다. 따라서 물리 세계 상호작용은 단순한 기능이 아니라 지능 자체가 형성되는 핵심 과정이라고 할 수 있다.

##  

## 01.04 Adaptive Behavior

![](images/image6.png){width="7.268055555555556in" height="7.268055555555556in"}

Adaptive Behavior is one of the most important characteristics of embodied intelligence and serves as a fundamental capability that enables intelligent agents to survive, learn, and operate effectively in dynamic environments. While traditional automation systems are designed to follow predefined rules and execute fixed procedures, adaptive behavior allows an agent to modify its actions, strategies, and internal representations in response to changing conditions. This capability enables an intelligent system to maintain performance, recover from unexpected situations, improve through experience, and continuously evolve over time. In embodied AI and robotics, adaptive behavior transforms a machine from a static executor of commands into a flexible and autonomous problem solver capable of functioning in real-world environments.

The concept of adaptive behavior originates from biology and evolutionary science. Every living organism must adapt to survive. Environmental conditions change constantly, resources become scarce, threats emerge unexpectedly, and social relationships evolve over time. Organisms that can adjust their behavior to new circumstances have a greater chance of survival and reproduction. Humans demonstrate adaptive behavior daily when learning new skills, responding to unforeseen events, adjusting plans, or modifying decisions based on new information. Intelligence, therefore, is not simply the ability to execute known solutions but also the ability to generate new solutions when existing ones are no longer effective.

In cognitive science, adaptive behavior is considered one of the defining characteristics of intelligence. An intelligent system must not only perceive its environment and make decisions but also evaluate whether its actions are achieving desired goals. If outcomes differ from expectations, the system should modify its behavior accordingly. This continuous cycle of observation, evaluation, adjustment, and improvement forms the basis of adaptive intelligence. Without adaptation, even highly capable systems become ineffective when operating conditions change.

Adaptive behavior begins with environmental awareness. An intelligent agent must first recognize that change has occurred. This recognition depends on perception systems that continuously monitor both the environment and the internal state of the agent. Cameras, LiDAR sensors, radar systems, microphones, tactile sensors, force sensors, GPS receivers, and inertial sensors provide information about changing conditions. Variations in lighting, terrain, weather, object positions, human activities, equipment status, or mission objectives may all require behavioral adaptation. The ability to detect change accurately is therefore the first prerequisite for adaptive behavior.

Once a change is detected, the agent must evaluate its significance. Not all environmental variations require behavioral modification. Some changes are minor and can be ignored, while others may fundamentally alter the success of a task. Intelligent systems must distinguish between noise and meaningful information. This process requires reasoning, prediction, and decision-making capabilities. The agent compares its expectations with observations and determines whether existing plans remain effective. If necessary, new strategies are generated and alternative actions are selected.

Learning is a central component of adaptive behavior. Adaptation is not merely reacting to change but improving future responses based on experience. Through learning, an agent develops knowledge about how different actions influence outcomes under various conditions. Reinforcement learning, imitation learning, self-supervised learning, online learning, and meta-learning all contribute to adaptive capabilities. These learning mechanisms allow agents to refine policies, update world models, and improve decision-making over time. The more experience an agent acquires, the more effective its adaptive behavior becomes.

One of the key mechanisms supporting adaptation is feedback. Every action produces consequences that can be observed through sensors. These consequences provide information about whether goals are being achieved. Feedback enables the agent to identify errors, measure performance, and adjust future behavior. This closed-loop interaction between action and observation creates a self-correcting system capable of continuous improvement. Adaptive behavior therefore depends heavily on feedback loops that connect perception, action, evaluation, and learning.

Adaptive behavior is closely related to uncertainty management. Real-world environments are inherently unpredictable. Weather conditions change, sensors produce noisy measurements, objects move unexpectedly, and human behavior is often difficult to anticipate. Intelligent agents cannot rely solely on predefined assumptions. Instead, they must continuously update their understanding of the world and adjust their actions accordingly. Adaptation allows agents to function effectively even when operating with incomplete information or under conditions that differ from those encountered during training.

In robotics, adaptive behavior is essential because physical environments rarely remain static. A mobile robot navigating a city street may encounter pedestrians, vehicles, construction zones, changing lighting conditions, and varying weather. A warehouse robot may face altered inventory layouts, unexpected obstacles, or equipment malfunctions. A service robot interacting with humans must adjust communication styles, movement patterns, and task execution strategies based on individual user preferences and situational context. In each case, adaptation enables the robot to continue functioning despite environmental variability.

Adaptive behavior also plays a critical role in manipulation tasks. Objects vary in shape, size, weight, texture, and material properties. A robotic manipulator cannot rely on a single grasping strategy for every object. Instead, it must continuously adjust grip force, movement trajectories, and manipulation techniques based on sensory feedback. Humans perform such adaptations naturally. We instinctively hold a fragile glass differently from a heavy toolbox. Adaptive robotic systems seek to achieve similar flexibility by continuously responding to sensory information.

The development of world models significantly enhances adaptive behavior. A world model is an internal representation that predicts how the environment will respond to actions. By simulating possible outcomes before acting, an agent can evaluate alternatives and select more effective strategies. When actual outcomes differ from predictions, the world model can be updated to improve future accuracy. Adaptation therefore becomes a process of continuously refining both behavior and understanding.

Modern embodied AI systems increasingly combine adaptive behavior with foundation models and multimodal perception systems. Foundation models provide broad prior knowledge acquired from large-scale datasets, while adaptive mechanisms allow this knowledge to be adjusted to specific environments and tasks. A robot equipped with a foundation model may understand general concepts about navigation or object manipulation, but adaptation enables it to apply that knowledge effectively within a particular environment. This combination of prior knowledge and experiential learning represents a powerful approach to creating flexible intelligent systems.

Adaptive behavior is also strongly connected to resilience and robustness. Robust systems maintain functionality despite disturbances, while resilient systems recover from failures and continue operating. Adaptation supports both capabilities by allowing agents to modify strategies when challenges arise. Instead of failing when assumptions are violated, adaptive agents seek alternative solutions and continue pursuing objectives. This flexibility is essential for long-term autonomy.

From the perspective of embodied intelligence, adaptive behavior serves as a bridge between experience and improvement. Embodied cognition explains how intelligence emerges from interactions between body and environment. Sensorimotor intelligence provides the mechanisms for perception and action. Grounded learning transforms experiences into meaningful knowledge. Physical world interaction generates the experiences themselves. Adaptive behavior uses feedback from these experiences to modify future behavior and improve performance. It converts experience into competence and competence into increasingly sophisticated intelligence.

Adaptive behavior is increasingly viewed as a critical requirement for Artificial General Intelligence. Human intelligence is characterized not by fixed knowledge but by the ability to learn, adapt, and solve novel problems. Future AGI systems will likely operate in open-world environments where predefined solutions are insufficient. Such systems must continuously adjust to new situations, integrate new knowledge, and develop new strategies. Adaptation therefore represents one of the most important pathways toward general intelligence.

As embodied AI continues to evolve, adaptive behavior will become even more central to intelligent system design. Future autonomous robots, service agents, industrial systems, healthcare assistants, and humanoid platforms will operate in environments that are complex, uncertain, and constantly changing. Their success will depend not only on perception, reasoning, and planning but also on their ability to adapt. Adaptive behavior transforms static automation into dynamic intelligence and provides the foundation for autonomous systems capable of learning throughout their lifetime. It is one of the essential pillars of embodied intelligence and a key enabler of future embodied AGI.

---

# 01_04 적응 행동 (Adaptive Behavior)

적응 행동(Adaptive Behavior)은 체화형 지능의 가장 중요한 특성 중 하나이며, 지능형 에이전트가 변화하는 환경 속에서 생존하고 학습하며 효과적으로 동작할 수 있도록 하는 핵심 능력이다. 전통적인 자동화 시스템이 미리 정의된 규칙과 절차를 수행하는 데 집중한다면, 적응 행동은 환경 변화에 따라 행동, 전략, 내부 모델을 수정할 수 있는 능력을 의미한다. 이를 통해 지능형 시스템은 성능을 유지하고, 예상치 못한 상황에서 회복하며, 경험을 통해 발전하고, 시간이 지남에 따라 지속적으로 향상될 수 있다. 체화형 AI와 로보틱스에서 적응 행동은 기계를 단순한 명령 수행 장치에서 실제 환경 속에서 문제를 해결하는 자율적이고 유연한 존재로 변화시킨다.

적응 행동의 개념은 생물학과 진화과학에서 비롯되었다. 모든 생명체는 생존을 위해 환경 변화에 적응해야 한다. 기후는 변하고, 자원은 부족해지며, 위험은 예기치 않게 등장하고, 사회적 관계도 변화한다. 이러한 변화에 적절히 대응할 수 있는 개체가 더 높은 생존 가능성을 가진다. 인간 역시 새로운 기술을 배우고, 예상치 못한 문제를 해결하며, 새로운 정보를 바탕으로 계획을 수정하는 과정에서 적응 행동을 보여준다. 따라서 지능은 단순히 이미 알고 있는 해결책을 실행하는 능력이 아니라, 새로운 상황에서 새로운 해결책을 만들어내는 능력이라고 할 수 있다.

인지과학에서는 적응 행동을 지능의 핵심 특성으로 본다. 지능형 시스템은 환경을 인식하고 의사결정을 내리는 것에 그치지 않고, 자신의 행동이 목표를 달성하고 있는지를 평가해야 한다. 만약 결과가 기대와 다르다면 행동을 수정해야 한다. 이러한 관찰, 평가, 조정, 개선의 반복 과정이 적응 지능의 기반이 된다. 적응 능력이 없다면 아무리 뛰어난 시스템도 환경 변화 앞에서는 쉽게 무력화될 수 있다.

적응 행동의 출발점은 환경 인식이다. 에이전트는 먼저 환경 변화가 발생했음을 감지해야 한다. 이를 위해 카메라, LiDAR, 레이더, 마이크, 촉각 센서, 힘 센서, GPS, IMU와 같은 다양한 센서를 활용한다. 조명 변화, 지형 변화, 날씨 변화, 물체 위치 변화, 사람의 행동 변화, 장비 상태 변화, 임무 변경 등은 모두 적응을 요구할 수 있는 요소들이다. 변화를 정확히 감지하는 능력은 적응 행동의 첫 번째 조건이다.

변화를 감지한 후에는 그 중요성을 평가해야 한다. 모든 변화가 행동 수정으로 이어질 필요는 없다. 일부 변화는 무시해도 되지만, 어떤 변화는 작업 성공 여부를 결정할 만큼 중요할 수 있다. 따라서 지능형 시스템은 노이즈와 의미 있는 정보를 구분해야 한다. 이를 위해 추론, 예측, 의사결정 능력이 활용된다. 에이전트는 기대한 결과와 실제 결과를 비교하고, 현재 전략이 여전히 유효한지 판단한 후 필요하면 새로운 계획을 수립한다.

학습은 적응 행동의 핵심 요소이다. 적응은 단순한 반응이 아니라 경험을 통해 미래 행동을 개선하는 과정이다. 강화학습, 모방학습, 자기지도학습, 온라인 학습, 메타학습과 같은 다양한 기법은 적응 능력을 향상시킨다. 이러한 학습 과정은 정책과 세계 모델을 지속적으로 업데이트하게 하며, 시간이 지날수록 더 나은 의사결정을 가능하게 한다.

피드백은 적응 행동을 가능하게 하는 핵심 메커니즘이다. 모든 행동은 결과를 만들어내고, 그 결과는 다시 센서를 통해 관찰된다. 이 정보는 목표 달성 여부를 평가하는 데 사용된다. 피드백을 통해 에이전트는 오류를 발견하고 성능을 측정하며 미래 행동을 수정한다. 이러한 폐쇄 루프 구조는 시스템을 자기 수정(Self-Correcting) 시스템으로 만든다.

적응 행동은 불확실성 관리와도 깊이 연결된다. 현실 세계는 예측 불가능하다. 날씨는 변하고, 센서는 오차를 포함하며, 사람의 행동은 예측하기 어렵다. 따라서 지능형 시스템은 고정된 가정에만 의존할 수 없다. 대신 환경에 대한 이해를 지속적으로 갱신하고 행동을 수정해야 한다. 적응은 불완전한 정보 속에서도 안정적으로 동작할 수 있게 해준다.

로봇 분야에서 적응 행동은 필수적이다. 야외를 이동하는 로봇은 보행자, 차량, 공사 구역, 조명 변화, 기상 조건을 만나게 된다. 물류 로봇은 창고 레이아웃 변화나 장애물에 대응해야 한다. 서비스 로봇은 사용자별 선호도와 상황에 따라 행동을 조정해야 한다. 이러한 환경에서 적응 능력은 로봇이 임무를 지속적으로 수행할 수 있도록 한다.

조작 작업에서도 적응은 중요하다. 물체는 모양, 크기, 무게, 재질이 모두 다르다. 로봇은 하나의 고정된 그립 전략만 사용할 수 없다. 물체에 따라 힘과 경로를 조정해야 한다. 인간이 유리컵과 공구상자를 다르게 잡는 것처럼, 로봇도 센서 피드백을 이용해 행동을 조정해야 한다.

세계 모델(World Model)은 적응 행동을 더욱 강력하게 만든다. 세계 모델은 행동 결과를 예측하는 내부 모델이다. 에이전트는 실제 행동 전에 다양한 시나리오를 시뮬레이션할 수 있다. 만약 결과가 예측과 다르면 모델을 수정하고 더욱 정확한 이해를 형성한다. 적응은 행동뿐 아니라 세계에 대한 이해 자체를 발전시키는 과정이다.

현대의 체화형 AI는 적응 행동을 파운데이션 모델 및 멀티모달 인식 시스템과 결합하고 있다. 파운데이션 모델은 방대한 사전 지식을 제공하고, 적응 메커니즘은 이를 특정 환경에 맞게 조정한다. 이러한 결합은 일반 지식과 실제 경험을 연결하여 더욱 유연한 지능을 만들어낸다.

적응 행동은 강인성(Robustness)과 회복탄력성(Resilience)의 기반이기도 하다. 강인한 시스템은 외란 속에서도 기능을 유지하고, 회복탄력성이 높은 시스템은 실패 이후에도 다시 정상 상태로 복구된다. 적응 능력은 예상치 못한 상황에서도 대안을 찾아 목표를 계속 추구할 수 있게 해준다.

체화형 지능의 관점에서 적응 행동은 경험과 성장을 연결하는 다리이다. 체화된 인지는 지능이 신체와 환경의 상호작용에서 발생함을 설명하고, 감각운동 지능은 지각과 행동을 연결하며, 그라운디드 학습은 경험을 의미 있는 지식으로 변환하고, 물리 세계 상호작용은 경험 자체를 제공한다. 적응 행동은 이러한 경험을 바탕으로 행동을 개선하고 성능을 향상시키는 역할을 수행한다.

많은 연구자들은 적응 행동을 AGI의 핵심 조건으로 보고 있다. 인간 지능의 본질은 고정된 지식이 아니라 새로운 상황에 적응하는 능력에 있기 때문이다. 미래의 AGI 역시 예측할 수 없는 개방형 환경에서 지속적으로 학습하고 새로운 전략을 만들어낼 수 있어야 한다.

체화형 AI가 발전함에 따라 적응 행동은 더욱 중요해질 것이다. 미래의 자율 로봇, 서비스 에이전트, 산업용 시스템, 의료 보조 시스템, 휴머노이드 로봇은 모두 복잡하고 변화하는 환경에서 동작하게 된다. 이들의 성공은 지각, 추론, 계획뿐 아니라 적응 능력에 달려 있다. 적응 행동은 정적인 자동화를 동적인 지능으로 전환하며, 평생학습이 가능한 자율 시스템의 핵심 기반이 된다. 이는 체화형 지능의 필수 요소이며 미래 체화형 AGI를 실현하기 위한 핵심 기술 중 하나이다.

##  

## 01.05 Embodied Intelligence Architectures

![](images/image7.png){width="7.268055555555556in" height="7.268055555555556in"}

Embodied Intelligence Architectures represent the system-level frameworks that integrate perception, cognition, learning, memory, reasoning, planning, control, and action into a unified intelligent agent. While previous topics such as embodied cognition, sensorimotor intelligence, grounded learning, physical world interaction, and adaptive behavior describe the fundamental principles of embodied intelligence, embodied intelligence architectures focus on how these principles are organized into practical systems capable of operating in real-world environments. They provide the structural blueprint that allows intelligent agents to transform sensory information into purposeful behavior while continuously learning and adapting through experience.

Traditional artificial intelligence architectures were primarily designed for information processing and symbolic reasoning. These systems typically separated perception, reasoning, and action into independent modules connected through predefined interfaces. While effective for controlled environments, such architectures often struggled when faced with uncertainty, incomplete information, and dynamic real-world conditions. Embodied intelligence architectures emerged to address these limitations by emphasizing continuous interaction between sensing, cognition, learning, and action. Instead of treating intelligence as a sequence of isolated processes, these architectures view intelligence as a dynamic and integrated system operating within a physical environment.

At the core of every embodied intelligence architecture lies the perception layer. This layer is responsible for acquiring information from the environment and converting raw sensor data into meaningful representations. In biological systems, perception is achieved through vision, hearing, touch, proprioception, and other sensory modalities. In robotic systems, perception relies on cameras, LiDAR, radar, microphones, tactile sensors, force sensors, GPS receivers, inertial measurement units, thermal sensors, and other sensing technologies. The perception layer continuously gathers information about the external environment and the internal state of the agent. Accurate perception is essential because all higher-level cognitive processes depend on the quality of incoming information.

Above the perception layer lies the representation and world modeling layer. Raw sensory observations alone are insufficient for intelligent behavior. An agent must organize information into structured representations that describe objects, people, locations, events, environmental dynamics, and relationships between them. World models serve as internal simulations of reality. They allow the agent to estimate current states, predict future states, and reason about the consequences of actions. Through continuous interaction with the environment, world models become increasingly accurate and comprehensive. Modern embodied AI systems often rely on learned world models that are continuously updated through experience rather than being manually programmed.

The cognitive layer forms the decision-making center of the architecture. This layer integrates reasoning, planning, goal management, problem solving, and task execution strategies. Cognitive processes use information provided by perception and world models to determine what actions should be taken. In humans, cognition involves conscious and unconscious reasoning processes that support decision-making in complex environments. In embodied AI systems, cognition may involve symbolic reasoning, neural reasoning, foundation models, planning algorithms, reinforcement learning policies, or hybrid approaches that combine multiple techniques. The cognitive layer transforms environmental understanding into actionable intentions.

Memory is another critical component of embodied intelligence architectures. Intelligent behavior depends not only on current observations but also on past experiences. Memory systems allow agents to store knowledge, recall previous interactions, recognize patterns, and accumulate expertise over time. Different forms of memory serve different purposes. Episodic memory stores specific experiences, semantic memory stores general knowledge, procedural memory stores learned skills, and working memory supports immediate decision-making. Advanced embodied architectures often integrate multiple memory systems that interact dynamically with perception, learning, and reasoning processes.

Learning mechanisms play a central role in embodied intelligence architectures. Unlike traditional software systems that rely entirely on predefined rules, embodied agents continuously improve through experience. Learning modules update world models, refine policies, acquire new skills, and improve performance over time. Reinforcement learning enables agents to learn through rewards and consequences. Imitation learning allows agents to acquire behaviors by observing demonstrations. Self-supervised learning extracts structure from sensory data without explicit labels. Online learning supports adaptation during operation. Together, these mechanisms transform static architectures into continuously evolving intelligent systems.

The action and control layer provides the physical embodiment of intelligence. Decisions generated by higher-level cognitive processes must ultimately be translated into physical actions. This layer includes motor controllers, motion planning systems, robotic manipulators, locomotion systems, drones, mobile platforms, and other actuation mechanisms. Effective control requires precise coordination between planning and execution. Actions must be adjusted continuously based on feedback from sensors and changes in environmental conditions. The action layer therefore forms a closed-loop relationship with perception, creating the perception-action cycle that defines embodied intelligence.

Feedback loops are among the most important features of embodied intelligence architectures. Traditional information processing systems often operate in a linear fashion. Embodied systems, however, continuously observe the consequences of their actions and modify behavior accordingly. Feedback enables error correction, adaptation, learning, and self-improvement. Every action generates new observations, and every observation influences future actions. This recursive interaction creates a dynamic system capable of responding to uncertainty and environmental change.

Modern embodied intelligence architectures increasingly incorporate foundation models and multimodal AI systems. Large Language Models, Vision-Language Models, Vision-Language-Action Models, and multimodal foundation models provide powerful capabilities for reasoning, language understanding, knowledge retrieval, and generalization. These models often serve as high-level cognitive engines within embodied systems. They allow robots to interpret natural language instructions, understand complex situations, generate plans, and communicate with humans. However, these capabilities must be integrated with perception, control, and world interaction systems to produce truly embodied intelligence.

World models have become a particularly important architectural component in recent years. Researchers increasingly view world models as essential for achieving higher levels of autonomy and general intelligence. A world model allows an agent to simulate possible futures, evaluate alternative actions, estimate risks, and plan long-term strategies. Rather than reacting solely to immediate sensory inputs, the agent can anticipate future consequences and make proactive decisions. This predictive capability significantly improves efficiency, safety, and adaptability.

Embodied intelligence architectures are also characterized by hierarchical organization. Different layers operate at different levels of abstraction and timescales. Low-level controllers manage motor actions in milliseconds. Mid-level systems handle navigation, manipulation, and task execution over seconds or minutes. High-level cognitive systems perform reasoning, planning, and goal management over longer timescales. Hierarchical architectures enable complex behavior while maintaining computational efficiency and scalability.

Cloud-edge collaboration is becoming an increasingly important aspect of embodied intelligence architectures. Many embodied systems distribute computation across local devices and cloud infrastructure. Real-time perception and control typically occur on edge computing platforms, while large-scale learning, model updates, simulation, and long-term memory management may be performed in cloud environments. This hybrid architecture combines the responsiveness of local computation with the scalability of cloud resources.

Human-robot interaction introduces additional architectural requirements. Embodied systems operating in human environments must understand language, social cues, gestures, emotions, intentions, and collaborative tasks. This requires integration between perception, language understanding, world modeling, and action planning. Future embodied architectures will increasingly support natural interaction between humans and intelligent machines.

Within the broader framework of embodied intelligence, embodied intelligence architectures serve as the unifying structure that brings together all other concepts. Embodied cognition provides the theoretical foundation. Sensorimotor intelligence supplies the perception-action mechanisms. Grounded learning creates meaningful knowledge from experience. Physical world interaction generates experiential data. Adaptive behavior enables continuous improvement. The architecture integrates these capabilities into a coherent system capable of autonomous operation.

As embodied AI continues to advance, embodied intelligence architectures are expected to evolve toward increasingly general and flexible forms of intelligence. Future systems will likely combine foundation models, world models, lifelong learning, multimodal perception, adaptive control, and social intelligence within unified frameworks. Such architectures may eventually support autonomous agents capable of understanding, learning, reasoning, and acting across a wide range of environments and tasks.

Ultimately, embodied intelligence architectures represent the engineering realization of embodied intelligence principles. They transform theoretical concepts into operational systems that can perceive, learn, reason, adapt, and act in the real world. By integrating perception, memory, learning, cognition, world modeling, and action into a unified architecture, these systems provide a practical pathway toward advanced autonomous robots, embodied AI, and ultimately embodied Artificial General Intelligence.

---

# 01_05 체화형 지능 아키텍처 (Embodied Intelligence Architectures)

체화형 지능 아키텍처(Embodied Intelligence Architectures)는 지각, 인지, 학습, 기억, 추론, 계획, 제어, 행동을 하나의 통합된 지능형 에이전트로 결합하는 시스템 수준의 프레임워크를 의미한다. 앞서 설명한 체화된 인지, 감각운동 지능, 그라운디드 학습, 물리 세계 상호작용, 적응 행동이 체화형 지능의 원리를 설명한다면, 체화형 지능 아키텍처는 이러한 원리들을 실제 시스템으로 구현하는 방법을 다룬다. 즉, 센서로부터 입력된 정보를 목적 있는 행동으로 전환하고, 경험을 통해 지속적으로 학습하고 적응할 수 있도록 하는 전체 구조를 정의한다.

전통적인 인공지능 아키텍처는 정보 처리와 기호 추론에 초점을 맞추었다. 이러한 시스템은 일반적으로 지각, 추론, 행동을 독립적인 모듈로 분리하여 설계하였다. 그러나 실제 환경은 불확실하고 끊임없이 변화하기 때문에 이러한 구조는 한계를 보였다. 체화형 지능 아키텍처는 이러한 문제를 해결하기 위해 센싱, 인지, 학습, 행동을 지속적으로 연결된 시스템으로 통합한다. 지능은 더 이상 순차적인 처리 과정이 아니라 환경 속에서 끊임없이 순환하는 동적 시스템으로 이해된다.

모든 체화형 지능 아키텍처의 가장 아래에는 지각 계층(Perception Layer)이 존재한다. 이 계층은 환경 정보를 수집하고 이를 의미 있는 형태로 변환하는 역할을 한다. 인간은 시각, 청각, 촉각, 고유수용감각 등을 사용하며, 로봇은 카메라, LiDAR, 레이더, 마이크, 촉각 센서, 힘 센서, GPS, IMU, 열화상 센서 등을 사용한다. 지각 계층은 외부 환경과 내부 상태에 대한 정보를 지속적으로 수집하며, 모든 고차원 인지 기능의 기반이 된다.

지각 계층 위에는 표현 및 세계 모델(World Model) 계층이 위치한다. 단순한 센서 데이터만으로는 지능적 행동이 불가능하다. 에이전트는 물체, 사람, 장소, 사건, 환경 변화와 같은 정보를 구조화된 형태로 표현해야 한다. 세계 모델은 현실 세계를 내부적으로 재현한 시뮬레이션 모델로 볼 수 있다. 이를 통해 현재 상태를 추정하고 미래 상태를 예측하며 행동의 결과를 분석할 수 있다. 현대의 체화형 AI는 고정된 모델 대신 경험을 통해 지속적으로 학습되는 세계 모델을 사용하는 방향으로 발전하고 있다.

인지 계층(Cognitive Layer)은 아키텍처의 의사결정 중심부이다. 이 계층은 추론, 계획, 목표 관리, 문제 해결, 작업 전략 수립을 담당한다. 인지 시스템은 지각과 세계 모델에서 제공된 정보를 활용하여 어떤 행동을 수행해야 하는지를 결정한다. 인간의 인지 과정과 유사하게, 체화형 AI에서는 심볼릭 추론, 신경망 기반 추론, 파운데이션 모델, 강화학습 정책, 하이브리드 추론 기법 등이 사용된다.

기억(Memory)은 체화형 지능 아키텍처의 또 다른 핵심 요소이다. 지능은 현재의 관찰만으로 이루어지지 않는다. 과거 경험을 기억하고 활용할 수 있어야 한다. 에피소드 기억은 특정 경험을 저장하고, 의미 기억은 일반 지식을 저장하며, 절차 기억은 기술과 행동 패턴을 저장한다. 작업 기억은 현재 의사결정을 지원한다. 이러한 다양한 기억 시스템은 지각, 학습, 추론과 긴밀하게 연결되어 장기적인 지능 발전을 가능하게 한다.

학습 계층(Learning Layer)은 체화형 지능 아키텍처를 살아 있는 시스템으로 만드는 요소이다. 전통적인 소프트웨어는 미리 정의된 규칙에 의존하지만, 체화형 에이전트는 경험을 통해 지속적으로 성장한다. 강화학습은 보상 기반 학습을 가능하게 하고, 모방학습은 인간 시범으로부터 기술을 습득하게 하며, 자기지도학습은 라벨 없는 데이터로부터 구조를 학습한다. 온라인 학습은 운영 중에도 지속적인 적응을 가능하게 한다.

행동 및 제어 계층(Action and Control Layer)은 지능의 물리적 표현을 담당한다. 상위 계층에서 생성된 계획은 실제 움직임으로 변환되어야 한다. 이 계층에는 이동 제어, 로봇 팔 제어, 그리퍼 제어, 드론 비행 제어, 자율주행 제어 등이 포함된다. 효과적인 제어는 센서 피드백을 바탕으로 지속적으로 조정되어야 하며, 이를 통해 현실 세계와의 폐쇄 루프를 형성한다.

피드백 루프(Feedback Loop)는 체화형 지능 아키텍처의 가장 중요한 특징 중 하나이다. 모든 행동은 새로운 관찰을 생성하고, 이 관찰은 미래 행동에 영향을 준다. 피드백은 오류 수정, 적응, 학습, 자기 개선을 가능하게 한다. 이러한 순환 구조 덕분에 체화형 시스템은 환경 변화에 대응하며 스스로 발전할 수 있다.

최근에는 파운데이션 모델과 멀티모달 AI가 체화형 지능 아키텍처에 통합되고 있다. LLM, VLM, VLA 모델은 언어 이해, 추론, 지식 검색, 일반화 능력을 제공한다. 이러한 모델은 고차원 인지 엔진 역할을 수행하며, 로봇이 자연어 명령을 이해하고 인간과 소통할 수 있도록 지원한다. 그러나 이러한 모델은 반드시 지각, 제어, 환경 상호작용 계층과 연결되어야만 진정한 체화형 지능을 구현할 수 있다.

세계 모델은 최근 가장 중요한 아키텍처 구성 요소로 주목받고 있다. 세계 모델은 가능한 미래를 시뮬레이션하고, 대안 행동을 평가하며, 위험을 분석하고, 장기 계획을 수립할 수 있도록 한다. 이를 통해 에이전트는 단순히 반응하는 존재가 아니라 미래를 예측하고 선제적으로 행동하는 존재가 된다.

체화형 지능 아키텍처는 일반적으로 계층적 구조(Hierarchical Architecture)를 가진다. 저수준 제어기는 밀리초 단위로 동작하며 모터를 제어한다. 중간 계층은 이동과 조작, 작업 수행을 담당한다. 상위 계층은 목표 관리, 추론, 계획을 수행한다. 이러한 계층 구조는 복잡한 행동을 효율적으로 구현할 수 있게 한다.

또한 최근에는 클라우드-엣지 협업 구조가 중요해지고 있다. 실시간 센싱과 제어는 엣지 컴퓨팅 장치에서 수행되고, 대규모 학습과 시뮬레이션, 모델 업데이트는 클라우드에서 수행된다. 이는 응답성과 확장성을 동시에 확보할 수 있는 구조이다.

인간과의 상호작용도 중요한 고려 요소이다. 인간 환경에서 동작하는 로봇은 언어, 제스처, 감정, 의도, 사회적 규범을 이해해야 한다. 따라서 미래의 체화형 지능 아키텍처는 인간과 자연스럽게 협력할 수 있는 사회적 지능을 포함하게 될 것이다.

체화형 지능 전체 구조에서 체화형 지능 아키텍처는 모든 요소를 통합하는 최종 프레임워크이다. 체화된 인지는 철학적 기반을 제공하고, 감각운동 지능은 지각과 행동의 메커니즘을 제공하며, 그라운디드 학습은 경험을 의미 있는 지식으로 변환하고, 물리 세계 상호작용은 경험 자체를 제공하며, 적응 행동은 지속적인 개선을 가능하게 한다. 아키텍처는 이러한 요소들을 하나의 통합 시스템으로 결합한다.

궁극적으로 체화형 지능 아키텍처는 체화형 지능 이론을 실제 구현 가능한 시스템으로 전환하는 공학적 청사진이다. 지각, 기억, 학습, 인지, 세계 모델, 행동을 통합함으로써 현실 세계를 이해하고 적응하며 행동할 수 있는 자율 시스템을 구현한다. 이는 미래의 자율 로봇, 체화형 AI, 그리고 궁극적으로 체화형 AGI를 향한 가장 중요한 기술적 기반이 될 것이다.
