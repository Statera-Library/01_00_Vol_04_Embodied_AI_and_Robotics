# 20_Robot_Foundation_Models 개요 (한글)

![](images/image1.png){width="7.268055555555556in" height="7.268055555555556in"}




**20_Robot_Foundation_Models**는 현대 로봇공학에서 가장 중요한 변화 중 하나인 로봇 파운데이션 모델(Robot Foundation Models)을 다룬다. 기존의 로봇 시스템은 특정 작업을 위해 설계되고 개발되는 경우가 많았으며, 새로운 작업을 수행하기 위해서는 별도의 프로그래밍과 엔지니어링이 필요했다. 반면 로봇 파운데이션 모델은 대규모 데이터와 사전학습을 기반으로 다양한 작업과 환경, 그리고 다양한 형태의 로봇에 적용 가능한 범용 지능 계층을 구축하는 것을 목표로 한다.



**20_00_Robot_Foundation_Model_Foundations**에서는 로봇 파운데이션 모델의 개념적 기초를 설명한다. 대규모 언어모델과 멀티모달 AI가 어떻게 로봇 분야로 확장될 수 있는지를 다루며, 표현 학습, 대규모 사전학습, 전이학습, 일반화 능력, 창발적 능력, 체화형 지능의 원리를 설명한다.



**20_01_Vision_Language_Action_Models**에서는 시각, 언어, 행동을 하나의 모델로 통합하는 접근법을 다룬다. 로봇은 사람의 언어 명령을 이해하고, 환경을 인식하며, 이를 실제 행동으로 변환해야 한다. 이 장에서는 멀티모달 추론, 언어-행동 매핑, 행동 생성, 명령 이해 기술을 설명한다.



**20_02_Robot_Data_at_Scale**에서는 대규모 로봇 데이터 구축 문제를 다룬다. 인터넷 텍스트와 달리 로봇 데이터는 수집 비용이 높고 표준화가 어렵다. 따라서 시뮬레이션 데이터, 플릿 학습 데이터, 원격 조작 데이터, 합성 데이터 등의 활용 방법과 데이터 표준화 전략을 설명한다.



**20_03_Generalist_Robot_Policies**는 다양한 작업을 수행할 수 있는 범용 정책 모델을 다룬다. 각각의 작업마다 별도의 제어기를 만드는 대신, 하나의 정책 모델이 여러 작업을 수행하도록 만드는 기술을 설명한다. 멀티태스크 학습, 계층형 정책, 스킬 조합, 정책 증류 등이 주요 주제이다.



**20_04_Instruction_Following_Robots**는 자연어 명령을 이해하고 수행하는 로봇을 다룬다. 인간은 자연어로 의도를 전달하기 때문에 로봇은 이를 이해하고 실행 가능한 행동으로 변환할 수 있어야 한다. 언어 기반 계획, 대화형 인터페이스, 문맥 이해, 작업 실행이 핵심 내용이다.



**20_05_Foundation_Models_for_Physical_AI**에서는 물리 AI(Physical AI) 관점에서 파운데이션 모델을 다룬다. 세계 모델(World Model), 멀티모달 추론, 장기 계획, 적응형 학습, 자율 의사결정 등을 통해 실제 물리 환경을 이해하고 상호작용하는 지능 시스템을 구축하는 방법을 설명한다.



전체적으로 이 장은 미래 로봇이 특정 작업 전용 기계가 아니라 다양한 상황과 작업에 적응할 수 있는 범용 지능 시스템으로 발전하는 과정을 설명하며, 차세대 로봇공학의 핵심 기술 방향을 제시한다.



---



# 전체 구조와의 연계성 (한글)



**20_Robot_Foundation_Models**는 전체 Embodied AI 및 Robotics 구조에서 거의 모든 기술이 융합되는 최상위 지능 계층 역할을 수행한다.



먼저 **컴퓨터 비전(Computer Vision)**, **객체 인식(Object Detection)**, **3D 인식(3D Perception)**, **센서 융합(Sensor Fusion)** 과 긴밀하게 연결된다. 파운데이션 모델은 다양한 센서 정보를 입력으로 받아 환경을 이해하기 때문에 고성능 인식 기술이 필수적이다.



또한 **SLAM**, **위치추정(Localization)**, **지도작성(Mapping)** 과도 밀접하게 연결된다. 로봇은 자신이 어디에 있는지 이해하고 주변 환경을 구조적으로 표현할 수 있어야 고차원적인 추론과 계획이 가능하다.



**경로계획(Path Planning)**, **모션플래닝(Motion Planning)**, **제어(Control)** 와의 연계성도 매우 중요하다. 파운데이션 모델이 고수준 의도를 생성하면 실제 움직임은 계획 및 제어 계층이 담당한다. 따라서 지능과 행동을 연결하는 인터페이스가 된다.



**강화학습(Reinforcement Learning)**, **모방학습(Imitation Learning)**, **세계모델(World Models)**, **자기지도학습(Self-Supervised Learning)** 은 파운데이션 모델이 지식을 학습하고 확장하는 핵심 학습 기술이다.



또한 **Edge AI**, **임베디드 컴퓨팅(Embedded Computing)**, **실시간 추론(Real-Time Inference)** 과도 연결된다. 아무리 거대한 모델이라도 결국은 실제 로봇 하드웨어에서 실행되어야 하기 때문이다. 따라서 모델 최적화와 엣지 배포 기술이 필수적이다.



**플릿 인텔리전스(Fleet Intelligence)**, **멀티로봇 시스템(Multi-Robot Systems)**, **클라우드 로보틱스(Cloud Robotics)** 와의 연결도 중요하다. 수천 대의 로봇이 수집한 데이터를 공유하고 학습함으로써 파운데이션 모델은 지속적으로 발전할 수 있다.



또한 **휴머노이드 로봇(Humanoid Robots)**, **산업용 로봇(Industrial Robots)**, **AMR**, **AGV**, **자율주행차(Autonomous Vehicles)**, **드론(Drones)** 과 같은 다양한 물리 플랫폼에 적용될 수 있는 범용 지능을 제공한다.



궁극적으로 **Embodied AGI**, **Physical AI**, 그리고 미래의 범용 지능 로봇으로 가는 핵심 단계가 바로 Robot Foundation Models이다. 이는 인식, 학습, 기억, 계획, 언어 이해, 행동 생성 기능을 하나의 통합된 지능 구조 안에 포함시키며, 미래 로봇의 인지 엔진(Cognitive Engine) 역할을 수행하게 된다.



## 한글 버전

![](images/image2.png){width="7.268055555555556in" height="7.268055555555556in"}




Robot Foundation Models(로봇 파운데이션 모델)은 로봇공학과 인공지능 역사에서 가장 중요한 패러다임 변화 중 하나를 의미한다. 이는 자연어 처리와 컴퓨터 비전 분야를 혁신한 Foundation Models(파운데이션 모델)의 개념을 물리 세계의 로봇으로 확장한 것이다. 대규모 언어모델(Large Language Models)이 하나의 사전학습 모델로 다양한 언어 작업을 수행할 수 있음을 보여주었듯이, Robot Foundation Models는 인식(Perception), 추론(Reasoning), 계획(Planning), 조작(Manipulation), 자율주행(Navigation), 인간-로봇 상호작용(Human-Robot Interaction)을 하나의 통합된 지능 계층으로 수행할 수 있는 범용 로봇 지능을 구축하는 것을 목표로 한다. 이는 Embodied AI(체화형 인공지능) 연구의 중심에 위치하며, 전통적인 로봇공학과 미래의 Physical AI(물리 AI)를 연결하는 핵심 개념이다.



기존 로봇 시스템은 대부분 특정 작업을 수행하기 위해 설계되었다. 산업용 로봇은 반복 생산 작업에 최적화되었고, 자율주행 로봇은 이동과 경로 계획에 집중되었으며, 서비스 로봇은 제한된 환경에서 동작하도록 개발되었다. 이러한 시스템은 높은 성능을 제공할 수 있었지만 새로운 환경이나 새로운 작업에 적응하기 어려웠다. 새로운 작업을 수행하기 위해서는 새로운 데이터 수집, 새로운 모델 학습, 새로운 소프트웨어 개발이 필요했다.



Robot Foundation Models는 이러한 한계를 극복하기 위해 등장하였다. 핵심 개념은 대규모 학습(Large-Scale Learning)을 통해 범용적인 지식을 습득하고 이를 다양한 작업에 활용하는 것이다. 로봇은 카메라 영상, LiDAR 데이터, 센서 정보, 인간 시연 데이터, 원격조작 데이터, 시뮬레이션 경험, 실제 운영 데이터 등을 활용하여 물리 세계에 대한 광범위한 지식을 학습한다. 이를 통해 특정 작업 전용 시스템이 아니라 다양한 문제를 해결할 수 있는 범용 지능을 구축한다.



Representation Learning(표현 학습, Representation Learning)은 Robot Foundation Models의 가장 중요한 기초 개념 중 하나이다. 로봇은 카메라, LiDAR, IMU, Force Sensor(힘 센서), Language Instruction(언어 명령) 등 다양한 정보를 입력으로 받는다. Foundation Model은 이러한 이질적인 데이터를 Shared Latent Space(공유 잠재 공간)로 변환하여 통합적으로 이해한다. 이 과정에서 물체와 기능, 행동과 결과, 명령과 동작 간의 관계가 학습된다.



Large-Scale Pretraining(대규모 사전학습, Large-Scale Pretraining)은 또 다른 핵심 요소이다. 인터넷 규모의 텍스트 데이터로 학습된 LLM과 유사하게, 로봇 파운데이션 모델은 대규모 로봇 경험 데이터를 활용하여 사전학습된다. 수백만 개의 로봇 행동 데이터, 수십억 개의 이미지, 수천 시간의 원격조작 기록, 방대한 시뮬레이션 환경 데이터가 학습에 사용될 수 있다. 이러한 과정은 특정 작업에 국한되지 않는 일반적인 물리 세계 지식을 형성한다.



Transfer Learning(전이학습, Transfer Learning)은 Foundation Model의 강력한 장점이다. 이미 학습된 범용 지식을 기반으로 새로운 작업에 빠르게 적응할 수 있다. 물류 로봇, 검사 로봇, 농업 로봇, 서비스 로봇, 의료 로봇 등 다양한 분야에서 적은 데이터만으로도 높은 성능을 달성할 수 있다.



Generalization(일반화, Generalization)은 Robot Foundation Models의 가장 중요한 목표 중 하나이다. 기존 로봇은 학습한 환경과 유사한 환경에서만 높은 성능을 보이는 경우가 많았다. 반면 Foundation Model은 새로운 환경, 새로운 물체, 새로운 사용자, 새로운 작업에 적응할 수 있어야 한다. 이는 진정한 범용 로봇 지능을 향한 핵심 단계이다.



Emergent Capabilities(창발적 능력, Emergent Capabilities) 또한 중요한 개념이다. 대규모 언어모델이 예상하지 못한 번역, 추론, 도구 사용 능력을 보여준 것처럼, 로봇 파운데이션 모델 역시 대규모 학습을 통해 새로운 조작 기술, 계획 능력, 환경 이해 능력을 스스로 획득할 가능성이 있다.



Embodied Intelligence(체화형 지능, Embodied Intelligence)는 Robot Foundation Models의 철학적 기반이다. 지능은 단순히 계산 과정에서 발생하는 것이 아니라 물리 세계와의 상호작용을 통해 형성된다는 관점이다. 로봇은 물체를 만지고, 이동하고, 충돌을 경험하고, 환경과 상호작용하면서 지식을 축적한다. 이러한 경험 기반 학습은 언어 모델만으로는 얻을 수 없는 물리적 이해를 제공한다.



Perception-Action Loop(인식-행동 루프, Perception-Action Loop)는 Foundation Model의 운영 구조를 설명한다. 로봇은 센서를 통해 환경을 인식하고, 내부 표현을 생성하며, 목표를 계획하고, 행동을 수행한 후, 결과를 다시 학습에 반영한다. 이러한 순환 구조는 로봇을 단순한 예측 시스템이 아니라 적응형 에이전트로 만든다.



World Models(세계 모델, World Models)는 Robot Foundation Models와 매우 밀접한 관계를 가진다. 세계 모델은 로봇 내부에 존재하는 환경의 예측 모델로서 미래 상태를 시뮬레이션하고 행동 결과를 예측한다. 이를 통해 로봇은 실제 행동 전에 위험성을 평가하고 최적의 행동을 계획할 수 있다.



Multimodal Learning(멀티모달 학습, Multimodal Learning)은 시각, 언어, 행동, 공간 정보, 촉각 정보 등을 하나의 모델로 통합한다. 기존 로봇은 인식, 계획, 제어를 각각 독립적인 모듈로 구성했지만, Robot Foundation Models는 이를 하나의 통합된 표현 공간 안에서 처리하려고 한다.



Scalability(확장성, Scalability)는 장기적인 발전 방향이다. 수천 대의 로봇이 운영되는 플릿(Fleet) 환경에서는 각 로봇이 수집한 경험을 통합하여 더 강력한 Foundation Model을 만들 수 있다. 이러한 집단 지능은 로봇 생태계 전체의 성능을 지속적으로 향상시킨다.



Robot Foundation Models는 또한 Humanoid Robots(휴머노이드 로봇), Industrial Robots(산업용 로봇), AMR(자율이동로봇), AGV(무인이송차량), Autonomous Vehicles(자율주행차), Drones(드론) 등 다양한 플랫폼에 적용될 수 있는 범용 지능 계층을 제공한다. 이는 특정 하드웨어에 종속되지 않는 지능을 의미한다.



Vision-Language-Action Models(비전-언어-행동 모델)은 이러한 개념을 더욱 발전시킨 형태이다. 로봇은 인간의 자연어 명령을 이해하고, 환경을 인식하며, 이를 실제 행동으로 변환할 수 있다. 이는 미래 범용 서비스 로봇과 Physical AI의 핵심 기술이 될 것으로 예상된다.



결국 Robot Foundation Model Foundations는 미래 로봇 지능의 이론적·기술적 토대를 제공한다. 이는 대규모 학습, 멀티모달 추론, 체화형 지능, 세계 모델, 일반화 능력, 확장 가능한 지능 구조를 통합한 새로운 로봇 패러다임이다. 이러한 기술은 Embodied AGI(체화형 범용인공지능)로 향하는 핵심 단계이며, 미래의 범용 지능 로봇과 Physical AI 시스템을 구현하는 중심 지능 계층으로 자리잡게 될 것이다.



## 한글 버전

![](images/image3.png){width="7.268055555555556in" height="7.268055555555556in"}




Vision-Language-Action Models(비전-언어-행동 모델, Vision-Language-Action Models)은 Robot Foundation Models(로봇 파운데이션 모델)과 Physical AI(물리 AI) 발전 과정에서 가장 중요한 기술 중 하나이다. 이 모델은 기존 Vision-Language Models(비전-언어 모델)의 개념을 확장하여 인식(Perception), 언어 이해(Language Understanding), 행동 생성(Action Generation)을 하나의 통합된 구조 안에서 수행한다. 기존 로봇 시스템은 인식, 계획, 제어를 별도의 모듈로 구성하는 경우가 많았지만, Vision-Language-Action Models는 이러한 과정을 하나의 학습 기반 아키텍처로 통합한다.



이 기술의 등장은 Large Language Models(대규모 언어모델), Vision Transformers(비전 트랜스포머), 그리고 Vision-Language Models의 성공적인 발전에 기반한다. 대규모 언어모델은 인터넷 규모의 텍스트 데이터에서 일반화 능력을 학습하였고, 비전 모델은 대규모 시각 데이터를 통해 강력한 시각 표현을 획득하였다. 이후 Vision-Language Models는 이미지와 언어를 연결하여 설명 생성, 질의응답, 멀티모달 추론을 가능하게 하였다. Vision-Language-Action Models는 여기에서 한 단계 더 나아가 로봇이 실제 행동을 수행할 수 있도록 한다.



Vision-Language-Action Models의 핵심은 Multimodal Representation Learning(멀티모달 표현 학습, Multimodal Representation Learning)이다. 로봇은 카메라, LiDAR, Depth Sensor(깊이 센서), IMU, Force Sensor(힘 센서), Tactile Sensor(촉각 센서), Language Instruction(언어 명령), 내부 상태 정보 등 다양한 입력을 받는다. 모델은 이러한 이질적인 데이터를 Shared Latent Space(공유 잠재 공간)로 통합하여 하나의 일관된 환경 표현을 생성한다.



Visual Perception(시각 인식, Visual Perception)은 Vision-Language-Action Models의 가장 중요한 기반 중 하나이다. 로봇은 물체를 인식하고, 위치를 추정하며, 환경을 이해하고, 행동 가능한 객체를 식별해야 한다. 최신 모델은 Transformer 기반의 Visual Encoder(비전 인코더)를 사용하여 고수준 의미 정보를 추출한다. 이를 통해 특정 작업에 종속되지 않는 범용 시각 표현을 학습할 수 있다.



Language Understanding(언어 이해, Language Understanding)은 인간과 로봇의 자연스러운 상호작용을 가능하게 한다. 사용자는 "컨베이어 옆의 빨간 상자를 집어라", "손상된 패널을 검사하라", "창고로 물품을 운반하라"와 같은 자연어 명령을 사용할 수 있다. Vision-Language-Action Models는 이러한 언어 명령을 이해하고 환경 정보와 결합하여 실행 가능한 행동 목표로 변환한다.



Language Grounding(언어 정합, Language Grounding)은 매우 중요한 기술적 과제이다. "왼쪽", "뒤쪽", "무거운", "깨지기 쉬운"과 같은 단어는 물리 환경 속에서만 의미를 가진다. Vision-Language-Action Models는 언어 표현과 실제 환경 객체를 연결함으로써 인간의 의도를 정확하게 이해할 수 있다.



Action Modeling(행동 모델링, Action Modeling)은 Vision-Language-Action Models를 기존 Vision-Language Models와 구별하는 핵심 요소이다. 로봇의 목적은 단순히 환경을 이해하는 것이 아니라 환경과 상호작용하는 것이다. Action Model은 관측 정보와 목표를 실제 행동으로 변환한다. 여기에는 자율주행, 경로 계획, 물체 조작, 검사, 이동, 공구 사용 등이 포함된다.



Imitation Learning(모방학습, Imitation Learning)은 Vision-Language-Action Models 학습의 중요한 기반이다. 인간 조작자나 전문가가 수행한 작업을 관찰함으로써 로봇은 행동 패턴을 학습할 수 있다. 원격조작(Teleoperation), 인간 시연(Demonstration), 전문가 정책(Expert Policy) 등이 주요 데이터 소스가 된다.



Behavior Cloning(행동 복제, Behavior Cloning)은 가장 널리 사용되는 방법 중 하나이다. 모델은 주어진 관측과 명령에 대해 전문가의 행동을 그대로 모방하도록 학습된다. 대규모 데이터셋과 Foundation Model 구조가 결합되면 예상보다 높은 일반화 성능을 달성할 수 있다.



Reinforcement Learning(강화학습, Reinforcement Learning)은 추가적인 최적화 수단으로 활용된다. 모방학습이 전문가 행동을 재현하는 데 초점을 맞춘다면, 강화학습은 환경과 상호작용하면서 더 나은 정책을 학습하도록 한다. 이를 통해 로봇은 훈련 데이터에 존재하지 않는 새로운 상황에도 적응할 수 있다.



Temporal Reasoning(시간적 추론, Temporal Reasoning)은 장기 작업 수행을 가능하게 한다. 조립, 물류, 검사와 같은 작업은 여러 단계의 행동을 포함한다. 따라서 로봇은 현재 상태뿐만 아니라 장기 목표를 고려해야 한다. Vision-Language-Action Models는 시계열 정보를 활용하여 장기 계획을 지원한다.



World Models(세계 모델, World Models)와의 통합도 점점 중요해지고 있다. 세계 모델은 행동의 미래 결과를 예측하는 내부 시뮬레이터 역할을 한다. 로봇은 행동을 수행하기 전에 결과를 예측하고 가장 적절한 행동을 선택할 수 있다. 이는 안전성과 효율성을 크게 향상시킨다.



Generalization(일반화, Generalization)은 Vision-Language-Action Models의 핵심 목표이다. 로봇은 새로운 환경, 새로운 객체, 새로운 작업에 적응할 수 있어야 한다. Foundation Model 기반 접근법은 이러한 일반화 능력을 제공하기 위해 설계되었다.



Cross-Embodiment Learning(교차 구현체 학습, Cross-Embodiment Learning)은 다양한 로봇 형태 간의 지식 공유를 목표로 한다. 휴머노이드 로봇, 산업용 로봇, AMR, AGV, 드론, 자율주행차가 동일한 Foundation Model 기반 지능을 공유할 수 있는 가능성을 제공한다.



대규모 데이터셋은 Vision-Language-Action Models 학습의 핵심 자원이다. 인터넷 데이터와 달리 로봇 데이터는 수집 비용이 높기 때문에 Fleet Learning(플릿 학습), Simulation(시뮬레이션), Digital Twin(디지털 트윈), Synthetic Data(합성 데이터) 기술이 적극 활용된다.



Simulation(시뮬레이션)은 특히 중요한 역할을 한다. NVIDIA Isaac Sim(엔비디아 아이작 심), Digital Twin 환경, 가상 세계를 활용하면 실제 환경에서 수집하기 어려운 수백만 건의 경험 데이터를 생성할 수 있다.



Edge AI(엣지 AI)와의 연계도 중요하다. 모델은 대규모 GPU 클러스터에서 학습되지만 실제 운용은 임베디드 플랫폼에서 수행된다. 따라서 Model Optimization(모델 최적화), Quantization(양자화), Hardware Acceleration(하드웨어 가속), Real-Time Inference(실시간 추론) 기술이 필수적이다.



Safety and Alignment(안전성 및 정렬, Safety and Alignment)은 인간 환경에서 동작하는 로봇에게 반드시 필요한 요소이다. 모델은 인간의 의도를 올바르게 해석하고 위험한 행동을 회피하며 예측 가능한 행동을 유지해야 한다.



결국 Vision-Language-Action Models는 미래 Physical AI의 핵심 인지 구조로 간주된다. 이는 로봇이 보는 것(Vision), 이해하는 것(Language), 수행하는 것(Action)을 하나의 통합된 시스템으로 연결한다. 이러한 기술은 범용 로봇 지능을 실현하는 핵심 단계이며, 미래 Embodied AI와 Robot Foundation Models의 중심 기술로 자리잡을 것으로 예상된다.



## 한글 버전

![](images/image4.png){width="7.268055555555556in" height="7.268055555555556in"}




Robot Data at Scale(대규모 로봇 데이터, Robot Data at Scale)는 현대 Robot Foundation Models(로봇 파운데이션 모델), Physical AI(물리 AI), 그리고 범용 로봇 지능을 가능하게 하는 가장 중요한 기반 요소 중 하나이다. Large Language Models(대규모 언어모델)이 인터넷 규모의 텍스트 데이터에 의해 가능해졌고, 현대 컴퓨터 비전 시스템이 수십억 장의 이미지 데이터에 의해 발전했듯이, 미래 로봇 지능은 대규모 로봇 경험 데이터에 의존하게 된다. 데이터는 학습, 적응, 일반화, 자율성을 가능하게 하는 핵심 자원이며, 미래 로봇의 성능은 알고리즘과 하드웨어뿐 아니라 데이터의 규모, 품질, 다양성에 의해 결정된다.



전통적으로 로봇 분야는 언어 모델이나 컴퓨터 비전 분야와 비교하여 데이터 확보가 훨씬 어려웠다. 텍스트 데이터는 웹사이트, 서적, 문서 등에서 쉽게 수집할 수 있고, 이미지 데이터 역시 인터넷과 공개 데이터셋을 통해 확보할 수 있다. 그러나 로봇 데이터는 실제 물리 세계와의 상호작용을 통해 생성된다. 이는 센서, 액추에이터, 환경, 작업, 운영 시간이 모두 필요하다는 것을 의미하며, 따라서 데이터 수집 비용이 훨씬 높다.



실제 환경에서 동작하는 로봇은 지속적으로 방대한 양의 데이터를 생성한다. 카메라(Camera)는 시각 정보를 제공하고, LiDAR는 공간 정보를 생성하며, IMU는 움직임 데이터를 기록한다. Force Sensor(힘 센서)는 물리적 접촉을 측정하고, Joint Encoder(관절 인코더)는 로봇 상태를 추적한다. GNSS(Global Navigation Satellite System)는 위치 정보를 제공하며, 다양한 환경 센서는 주변 상황을 기록한다. 모든 행동, 성공, 실패, 수정 과정, 인간과의 상호작용은 학습 가능한 데이터가 된다.



대규모 데이터가 중요한 이유는 물리 세계의 복잡성 때문이다. 실제 환경은 매우 다양한 변수를 포함한다. 조명 조건은 계속 변하고, 물체는 다양한 형태와 위치로 존재하며, 인간 행동은 예측하기 어렵다. 또한 센서 특성도 시간에 따라 변화한다. 제한된 데이터만으로 학습한 모델은 새로운 상황에서 쉽게 실패할 수 있다. 반면 대규모 데이터셋은 다양한 경험을 제공함으로써 일반화 능력을 향상시킨다.



데이터의 규모만큼 중요한 것이 데이터 다양성(Data Diversity)이다. 수백만 개의 유사한 데이터보다 적더라도 다양한 환경과 상황을 포함한 데이터셋이 더 가치 있을 수 있다. 효과적인 Robot Foundation Models는 다양한 작업, 환경, 로봇 형태, 센서 구성, 날씨 조건, 물체 종류, 사용자 행동 패턴을 학습해야 한다. 이러한 다양성은 모델이 특정 사례를 암기하는 것이 아니라 일반적인 원리를 학습하도록 만든다.



로봇 데이터는 본질적으로 Multimodal Data(멀티모달 데이터)이다. 시각 정보뿐 아니라 깊이 정보, 언어 명령, 촉각 데이터, 힘 데이터, 로봇 상태 정보, 공간 정보, 행동 기록 등이 함께 존재한다. 따라서 Robot Data at Scale은 단순한 이미지 데이터셋 구축이 아니라 다양한 정보 간의 관계를 학습할 수 있는 멀티모달 데이터 생태계를 구축하는 것을 의미한다.



Teleoperation(원격조작, Teleoperation)은 로봇 데이터 수집의 중요한 방법이다. 인간 조작자가 로봇을 직접 제어하면서 물체를 집거나 이동하거나 조작하는 과정을 기록한다. 이러한 데이터는 Imitation Learning(모방학습)과 Behavior Cloning(행동 복제)에 매우 유용하다. 최근의 Vision-Language-Action Models는 대규모 원격조작 데이터에 크게 의존하고 있다.



Fleet Learning(플릿 학습, Fleet Learning)은 또 다른 강력한 데이터 수집 방식이다. 수백 대 또는 수천 대의 로봇이 서로 다른 장소에서 운영되면서 생성한 데이터를 중앙 시스템에 통합한다. 물류 로봇, 자율주행차, 농업 로봇, 산업용 로봇이 수집한 경험은 전체 시스템의 지능 향상에 활용될 수 있다. Fleet Learning은 개별 경험을 집단 지능으로 전환하는 핵심 메커니즘이다.



Simulation(시뮬레이션, Simulation)은 데이터 확장의 핵심 수단이다. 실제 환경에서 데이터를 수집하는 것은 비용이 높고 위험할 수 있다. NVIDIA Isaac Sim(엔비디아 아이작 심), Gazebo(가제보), Webots(웹오츠), MuJoCo(뮤조코), Digital Twin(디지털 트윈) 환경은 수백만 건의 상호작용 데이터를 생성할 수 있다. 이를 통해 실제 환경에서 수집하기 어려운 극한 상황과 실패 사례도 학습할 수 있다.



Synthetic Data Generation(합성 데이터 생성, Synthetic Data Generation)은 시뮬레이션을 더욱 확장한 개념이다. 실제 카메라 없이도 포토리얼리스틱 이미지, 깊이 맵, 객체 라벨, 행동 시퀀스를 생성할 수 있다. 최근 Generative AI(생성형 AI) 기술의 발전으로 합성 데이터의 품질이 크게 향상되고 있다.



Self-Supervised Learning(자기지도학습, Self-Supervised Learning)은 대규모 데이터 활용의 핵심 기술이다. 로봇 데이터는 수동 라벨링 비용이 매우 높다. 따라서 로봇은 미래 상태 예측, 센서 정합, 환경 모델링 등을 통해 스스로 학습해야 한다. 이러한 접근법은 라벨 없는 데이터를 활용하여 풍부한 표현을 학습할 수 있게 한다.



Data Quality(데이터 품질, Data Quality)는 데이터 규모만큼 중요하다. 센서 노이즈, 잘못된 보정, 손상된 기록, 불완전한 경로 데이터, 편향된 샘플링은 모델 성능을 저하시킬 수 있다. 따라서 데이터 정제, 검증, 필터링, 품질 관리가 필수적이다.



Data Standardization(데이터 표준화, Data Standardization)은 미래 로봇 생태계의 중요한 과제이다. 서로 다른 기업과 연구기관은 서로 다른 파일 형식, 센서 구성, 좌표계, 메타데이터 구조를 사용한다. Open X-Embodiment와 같은 프로젝트는 이러한 문제를 해결하기 위해 공통 데이터 표준을 구축하려고 한다.



Data Storage and Infrastructure(데이터 저장 및 인프라, Data Storage and Infrastructure) 역시 매우 중요하다. 대규모 로봇 플릿은 수 페타바이트(Petabyte) 이상의 데이터를 생성할 수 있다. 이를 효율적으로 저장, 검색, 동기화, 분석하기 위한 클라우드 인프라와 고성능 스토리지 시스템이 필요하다.



Privacy and Security(개인정보 보호 및 보안, Privacy and Security)도 중요한 이슈이다. 서비스 로봇, 의료 로봇, 자율주행차는 민감한 정보를 포함한 데이터를 수집할 수 있다. 따라서 데이터 익명화, 암호화, 접근 제어, 규제 준수 체계가 필요하다.



Robot Data at Scale은 Foundation Models와 직접적으로 연결된다. 대규모 멀티모달 데이터셋은 모델이 다양한 작업과 환경에 적용 가능한 일반적인 표현을 학습할 수 있도록 한다. 또한 World Models(세계 모델), Generalist Robot Policies(범용 로봇 정책), Vision-Language-Action Models의 핵심 학습 자원 역할을 수행한다.



미래에는 전 세계에 배치된 수많은 Autonomous Robots(자율 로봇), Humanoid Robots(휴머노이드 로봇), Autonomous Vehicles(자율주행차), Drones(드론), Industrial Robots(산업용 로봇)이 지속적으로 데이터를 생성하게 될 것이다. 이러한 집단 경험은 차세대 Robot Foundation Models의 핵심 자원이 될 것이다.



결국 Robot Data at Scale은 미래 Physical AI를 위한 연료(Fuel)와 같다. 데이터는 로봇이 세상을 이해하고, 인간의 의도를 파악하며, 새로운 기술을 습득하고, 환경 변화를 예측하며, 다양한 작업에 일반화할 수 있도록 만드는 근본적인 자원이다. 미래 Embodied AI의 경쟁력은 결국 얼마나 방대한 양의 고품질 로봇 데이터를 확보하고 활용할 수 있는가에 의해 결정될 가능성이 매우 높다.



## 한글 버전

![](images/image5.png){width="7.268055555555556in" height="7.268055555555556in"}




Generalist Robot Policies(범용 로봇 정책, Generalist Robot Policies)는 Robot Foundation Models(로봇 파운데이션 모델)과 Physical AI(물리 AI)의 발전 과정에서 등장한 가장 중요한 개념 중 하나이다. 기존 로봇 시스템은 대부분 작업별(Task-Specific) 정책에 의존하였다. 물체를 집는 로봇은 별도의 정책을 사용하고, 자율주행 로봇은 또 다른 정책을 사용하며, 조작 로봇은 별도의 제어 구조를 필요로 했다. 이러한 방식은 특정 작업에서는 매우 높은 성능을 제공하지만, 다양한 작업과 환경에 대응하기 위해서는 막대한 개발 비용과 유지보수 비용이 필요하다. Generalist Robot Policies는 하나의 통합된 정책으로 다양한 작업을 수행할 수 있도록 함으로써 이러한 문제를 해결하려고 한다.



이 개념은 인간 지능에 대한 관찰에서 출발한다. 인간은 걷기, 운전, 요리, 대화, 문제 해결을 위해 각각 다른 두뇌를 사용하지 않는다. 하나의 인지 시스템이 다양한 작업을 수행하며, 한 분야에서 습득한 지식은 다른 분야에도 활용될 수 있다. Generalist Robot Policies 역시 이러한 원리를 로봇에 적용하여 하나의 정책 구조가 여러 종류의 행동을 지원하도록 설계된다.



로봇 정책(Policy)은 관측(Observation)에서 행동(Action)으로의 매핑(Mapping)이라고 정의할 수 있다. 센서는 환경 정보를 제공하고, 로봇의 내부 상태는 현재 상황을 설명하며, 정책은 다음에 수행해야 할 행동을 결정한다. 기존 정책은 특정 작업에 최적화되어 있었지만, Generalist Robot Policies는 다양한 작업과 환경에서 학습되어 범용성을 확보한다.



Generalist Robot Policies가 필요한 가장 큰 이유는 실제 환경의 다양성 때문이다. 물류창고에서는 새로운 상품이 등장하고, 서비스 로봇은 새로운 사용자를 만나며, 산업용 로봇은 변화하는 생산 환경에서 동작해야 한다. 자율주행 차량 역시 매일 새로운 교통 상황을 경험한다. 좁은 범위의 데이터로 학습된 정책은 이러한 변화에 쉽게 대응하지 못한다. 반면 범용 정책은 다양한 경험을 통해 더 높은 일반화 능력을 획득한다.



Multi-Task Learning(멀티태스크 학습, Multi-Task Learning)은 Generalist Robot Policies의 핵심 구성 요소이다. 여러 작업을 별도의 모델로 학습하는 대신 하나의 모델이 동시에 다양한 작업을 학습한다. 여기에는 자율주행, 물체 조작, 검사, 장애물 회피, 탐색, 인간과의 상호작용 등이 포함될 수 있다. 이러한 공동 학습은 공통적인 지식을 공유하게 하며, 결과적으로 더 높은 효율성과 일반화 능력을 제공한다.



Shared Representation Learning(공유 표현 학습, Shared Representation Learning)도 중요한 개념이다. 객체 인식, 공간 이해, 환경 예측, 언어 이해는 다양한 작업에서 공통적으로 필요하다. 따라서 범용 정책은 이러한 공통 능력을 하나의 표현 공간 안에서 학습한다. 이를 통해 중복 학습을 줄이고 새로운 작업에 대한 적응 속도를 높일 수 있다.



Transfer Learning(전이학습, Transfer Learning)은 범용 정책의 핵심 장점이다. 한 환경이나 작업에서 습득한 지식을 다른 환경으로 이전할 수 있다. 예를 들어 창고에서 학습한 조작 기술이 제조 공정에 적용될 수 있으며, 시뮬레이션에서 학습한 자율주행 능력이 실제 환경에서도 활용될 수 있다.



Skill Reusability(기술 재사용성, Skill Reusability)는 범용 정책의 또 다른 특징이다. 많은 작업은 물체 집기, 이동하기, 밀기, 운반하기, 검사하기와 같은 기본 기술의 조합으로 이루어진다. 범용 정책은 이러한 기술을 재사용 가능한 형태로 학습하여 다양한 작업을 수행할 수 있도록 한다.



Hierarchical Policy Architectures(계층형 정책 구조, Hierarchical Policy Architectures)는 범용성을 높이는 중요한 방법이다. 상위 계층은 목표와 계획을 담당하고, 하위 계층은 실제 모터 제어를 수행한다. 예를 들어 상위 정책은 "공구를 가져와라"라는 목표를 생성하고, 하위 정책은 이동, 집기, 운반 등의 행동을 수행한다.



Foundation Models(파운데이션 모델, Foundation Models)의 발전은 Generalist Robot Policies 연구를 크게 가속화하였다. 대규모 사전학습 모델은 객체, 환경, 언어, 상호작용에 대한 풍부한 지식을 제공한다. 따라서 로봇은 처음부터 학습하지 않고 기존의 지식을 활용하여 빠르게 적응할 수 있다.



Vision-Language-Action Models(비전-언어-행동 모델, Vision-Language-Action Models)의 등장은 범용 정책을 더욱 강력하게 만들었다. 이러한 모델은 시각 정보, 언어 명령, 행동 데이터를 동시에 학습한다. 사용자는 자연어로 목표를 제시할 수 있으며, 로봇은 이를 이해하고 적절한 행동을 생성할 수 있다.



Imitation Learning(모방학습, Imitation Learning)은 범용 정책 학습의 핵심 방법 중 하나이다. 인간 전문가의 행동 데이터를 활용하여 로봇은 다양한 작업 수행 방법을 학습한다. 대규모 시연 데이터는 범용 기술 형성에 중요한 역할을 한다.



Reinforcement Learning(강화학습, Reinforcement Learning)은 모방학습을 보완한다. 로봇은 환경과 상호작용하면서 스스로 더 나은 정책을 발견할 수 있다. 최근에는 모방학습, 강화학습, 자기지도학습(Self-Supervised Learning)을 통합한 학습 구조가 많이 연구되고 있다.



Robot Data at Scale(대규모 로봇 데이터, Robot Data at Scale)은 범용 정책의 핵심 자원이다. 다양한 환경과 작업에서 수집된 데이터가 많을수록 일반화 능력도 향상된다. 원격조작(Teleoperation), 플릿 학습(Fleet Learning), 시뮬레이션(Simulation), 실제 운영 데이터가 중요한 데이터 소스가 된다.



Cross-Embodiment Learning(교차 구현체 학습, Cross-Embodiment Learning)은 매우 중요한 연구 방향이다. 미래의 범용 정책은 휴머노이드 로봇(Humanoid Robots), 산업용 로봇(Industrial Robots), AMR(Autonomous Mobile Robots), AGV(Automated Guided Vehicles), 드론(Drones), 자율주행차(Autonomous Vehicles)에 공통적으로 적용될 수 있는 지능을 목표로 한다.



World Models(세계 모델, World Models)은 범용 정책과 밀접하게 연결된다. 세계 모델은 미래 상태를 예측하는 내부 시뮬레이터 역할을 수행한다. 이를 통해 로봇은 행동의 결과를 예측하고 더 나은 결정을 내릴 수 있다.



Long-Horizon Planning(장기 계획, Long-Horizon Planning)은 범용 정책이 해결해야 할 중요한 과제이다. 실제 작업은 수십 개 이상의 행동을 포함하는 경우가 많다. 따라서 로봇은 장기 목표를 유지하면서 행동을 계획해야 한다.



Safety and Reliability(안전성과 신뢰성, Safety and Reliability) 역시 필수 요소이다. 범용 정책은 다양한 작업을 수행할 수 있는 만큼 예측하지 못한 행동을 생성할 가능성도 존재한다. 따라서 불확실성 추정, 정책 검증, 인간 감독, 안전 모니터링이 반드시 포함되어야 한다.



결국 Generalist Robot Policies는 미래 Physical AI와 Embodied Intelligence의 핵심 의사결정 계층이 될 것으로 예상된다. 이는 다양한 작업과 환경, 다양한 로봇 형태를 지원하는 범용 행동 생성 시스템이며, 지식을 행동으로 변환하는 핵심 메커니즘이다. Robot Foundation Models가 로봇의 두뇌라면, Generalist Robot Policies는 그 두뇌가 실제 행동을 수행하도록 만드는 실행 엔진이라고 할 수 있다. 이는 범용 로봇 지능(General-Purpose Robotic Intelligence)으로 향하는 가장 중요한 단계 중 하나로 평가되고 있다.



## 한글 버전

![](images/image6.png){width="7.268055555555556in" height="7.268055555555556in"}




Instruction-Following Robots(명령 수행 로봇, Instruction-Following Robots)는 로봇공학, 인공지능, 그리고 Embodied Intelligence(체화형 지능, Embodied Intelligence)의 발전 과정에서 가장 중요한 기술 중 하나이다. 기존 로봇 시스템은 명시적인 프로그램, 규칙 기반 로직, 사전에 정의된 작업 절차에 의존하였다. 이러한 시스템은 특정 작업에서는 매우 높은 성능을 제공하지만 새로운 작업이나 변화하는 환경에서는 유연성이 부족하다. 반면 Instruction-Following Robots는 인간이 사용하는 자연스러운 의사소통 방식을 이해하고 이를 실제 행동으로 변환할 수 있도록 설계된다.



Instruction-Following Robots의 핵심 개념은 인간의 의도를 이해하는 것이다. 사람들은 로봇에게 모터 속도나 관절 각도를 직접 지시하지 않는다. 대신 "파란색 공구함을 가져와라", "손상된 패널을 검사하라", "창고 선반을 정리하라", "방문객을 안내하라"와 같은 고수준 명령을 사용한다. 인간은 이러한 명령을 들으면 자동으로 목표를 이해하고 세부 계획을 수립한다. Instruction-Following Robots는 이러한 인간 수준의 목표 이해 능력을 로봇에 구현하려고 한다.



Large Language Models(대규모 언어모델, Large Language Models)의 발전은 이 분야를 크게 가속화하였다. 과거에는 엔지니어가 모든 작업을 직접 프로그래밍해야 했지만, 현대 언어모델은 자연어를 이해하고 의도를 추론하며 계획을 생성할 수 있다. 이를 로봇 시스템과 결합하면 사용자는 자연어로 목표를 전달하고 로봇은 이를 실제 행동으로 변환할 수 있다.



Natural Language Understanding(자연어 이해, Natural Language Understanding)은 명령 수행 로봇의 핵심 요소이다. 인간의 언어는 모호하고 상황 의존적이며 매우 유연하다. 예를 들어 "테이블을 정리해라"라는 명령은 어떤 테이블인지, 어떤 물건을 치워야 하는지, 닦는 작업이 포함되는지에 따라 의미가 달라질 수 있다. 따라서 로봇은 언어 자체뿐만 아니라 상황(Context)을 함께 이해해야 한다.



Language Grounding(언어 정합, Language Grounding)은 자연어를 실제 물리 세계와 연결하는 과정이다. "왼쪽", "뒤쪽", "입구 근처", "깨지기 쉬운", "무거운"과 같은 표현은 실제 환경과 연결되어야만 의미를 가진다. 로봇은 언어 표현을 환경 속의 객체와 위치, 행동에 연결함으로써 올바르게 명령을 수행할 수 있다.



Vision-Language Integration(비전-언어 통합, Vision-Language Integration)은 현대 명령 수행 시스템의 핵심 기반이다. 카메라는 환경을 관찰하고 언어 모델은 사용자의 명령을 이해한다. 멀티모달 학습(Multimodal Learning)을 통해 시각 정보와 언어 정보를 하나의 표현 공간으로 통합함으로써 로봇은 명령 대상 객체를 식별하고 공간 관계를 이해할 수 있다.



Task Planning(작업 계획, Task Planning)은 명령을 행동으로 변환하는 중요한 과정이다. 인간의 명령은 보통 목표만 제시할 뿐 세부 절차를 제공하지 않는다. 예를 들어 "검사 장비를 준비하라"는 명령은 공구 찾기, 배터리 확인, 장비 정렬, 위치 이동 등 여러 하위 작업으로 구성될 수 있다. 로봇은 이러한 목표를 세부 행동으로 분해해야 한다.



Hierarchical Planning(계층형 계획, Hierarchical Planning)은 이를 지원하는 대표적인 구조이다. 상위 계층은 목표와 계획을 생성하고, 하위 계층은 실제 이동과 조작을 수행한다. 이를 통해 로봇은 고수준 추론과 저수준 제어를 동시에 수행할 수 있다.



Reasoning(추론, Reasoning)은 명령 수행 로봇의 고급 능력을 결정하는 요소이다. 인간의 명령은 종종 상식(Common Sense), 인과관계(Causal Relationship), 시간적 관계(Temporal Relationship)를 포함한다. 예를 들어 "글을 쓸 수 있는 것을 가져와라"라는 명령을 들으면 펜이나 연필을 가져와야 한다는 사실을 이해해야 한다. 이러한 능력은 단순한 규칙 기반 시스템으로는 구현하기 어렵다.



Memory Systems(기억 시스템, Memory Systems)은 지속적인 상호작용을 가능하게 한다. 로봇은 사용자의 선호도, 과거 명령, 현재 작업 상태, 환경 변화 등을 기억할 수 있어야 한다. 장기 기억(Long-Term Memory)은 사용자 맞춤형 서비스와 장기적인 협업을 가능하게 한다.



Interactive Communication(상호작용형 의사소통, Interactive Communication)은 고급 로봇의 특징이다. 인간은 종종 불완전하거나 모호한 명령을 제공한다. 따라서 로봇은 필요할 경우 질문을 통해 의도를 확인하고, 진행 상황을 보고하며, 추가 정보를 요청할 수 있어야 한다.



Learning from Human Feedback(인간 피드백 학습, Learning from Human Feedback)은 지속적인 성능 향상을 가능하게 한다. 사용자는 로봇의 행동을 수정하거나 평가할 수 있으며, 로봇은 이를 학습하여 더 나은 행동 정책을 형성할 수 있다.



Vision-Language-Action Models(비전-언어-행동 모델, Vision-Language-Action Models)은 Instruction-Following Robots를 구현하는 대표적인 구조이다. 이 모델은 시각 인식, 언어 이해, 행동 생성을 하나의 모델 안에서 수행한다. 이미지, 비디오, 언어 명령, 행동 시연 데이터를 대규모로 학습함으로써 로봇은 자연어 명령을 직접 행동으로 변환할 수 있다.



Generalization(일반화, Generalization)은 이 분야의 핵심 목표이다. 로봇은 학습하지 않은 새로운 명령도 수행할 수 있어야 한다. 이는 Robot Foundation Models(로봇 파운데이션 모델)의 발전과 밀접하게 연결되어 있으며, 대규모 사전학습을 통해 가능해진다.



World Models(세계 모델, World Models)은 행동 결과를 예측함으로써 명령 수행 능력을 향상시킨다. 로봇은 실제 행동 전에 결과를 시뮬레이션하여 가장 적절한 행동을 선택할 수 있다. 이는 안전성과 효율성을 동시에 향상시킨다.



Instruction-Following Robots는 Physical AI(물리 AI, Physical AI)의 핵심 구성 요소이기도 하다. 물리 환경에서 동작하는 AI 시스템은 인간과 지속적으로 상호작용해야 하며, 자연어는 가장 효율적인 의사소통 수단 중 하나이다. 따라서 명령 수행 능력은 미래 Physical AI 시스템의 필수 기능이 될 가능성이 높다.



적용 분야는 매우 광범위하다. 서비스 로봇은 가정과 병원에서 사용자 지원을 수행할 수 있고, 산업용 로봇은 생산 현장의 요구에 유연하게 대응할 수 있으며, 물류 로봇은 변화하는 작업 지시에 적응할 수 있다. 휴머노이드 로봇은 인간 중심 환경에서 범용적인 지원을 제공할 수 있다.



Safety and Alignment(안전성과 정렬, Safety and Alignment)은 반드시 고려되어야 한다. 로봇은 인간의 의도와 안전 규칙에 부합하도록 행동해야 한다. 이를 위해 불확실성 추정(Uncertainty Estimation), 정책 검증(Policy Validation), 인간 감독(Human Oversight), 안전 모니터링(Safety Monitoring)이 필요하다.



궁극적으로 Instruction-Following Robots는 인간과 로봇 사이의 가장 자연스러운 인터페이스를 제공한다. 로봇이 언어를 이해하고, 의도를 추론하며, 계획을 수립하고, 실제 행동을 수행할 수 있게 함으로써 Robot Foundation Models와 Physical AI의 핵심 응용 분야를 형성한다. 이는 미래 Embodied AGI(체화형 범용인공지능, Embodied AGI)로 가는 중요한 단계이며, 로봇을 단순한 자동화 장비에서 인간과 협력하는 지능형 파트너로 변화시키는 핵심 기술이 될 것이다.



## 한글 버전

![](images/image7.png){width="7.268055555555556in" height="7.268055555555556in"}




Foundation Models for Physical AI(물리 AI를 위한 파운데이션 모델, Foundation Models for Physical AI)는 인공지능, 로봇공학, 체화형 지능(Embodied Intelligence), 자율 시스템 기술이 하나의 통합된 지능 구조로 융합되는 개념이다. 기존 AI 시스템은 주로 텍스트, 이미지, 데이터베이스, 소프트웨어 환경과 같은 디지털 세계에서 동작하였다. 반면 Physical AI(물리 AI, Physical AI)는 지능을 실제 물리 세계로 확장한다. 이는 단순히 환경을 인식하는 것을 넘어 행동하고, 적응하고, 학습하며, 경험을 통해 지속적으로 발전하는 지능 시스템을 의미한다. Foundation Models for Physical AI는 이러한 시스템의 인지 기반(Cognitive Infrastructure)을 제공하며, 미래의 로봇, 자율주행차, 드론, 산업 자동화 시스템, 서비스 로봇을 위한 핵심 기술이 된다.



Physical AI의 기본 철학은 지능이 신체와 환경의 상호작용 속에서 형성된다는 것이다. 인간은 관찰하고, 만지고, 이동하고, 조작하며, 행동 결과를 경험함으로써 지식을 습득한다. Physical AI 역시 Perception(인식), Action(행동), Feedback(피드백), Adaptation(적응)을 통해 학습하는 시스템을 목표로 한다. Foundation Models는 이러한 학습을 대규모로 수행할 수 있도록 하는 핵심 구조이다.



기존 로봇은 인식, 위치추정, 계획, 제어, 의사결정 모듈을 각각 독립적으로 개발하는 경우가 많았다. 이러한 구조는 특정 환경에서는 효과적이지만 새로운 상황에 대한 일반화 능력이 부족하다. Foundation Models for Physical AI는 이러한 모듈을 하나의 통합된 표현 공간 안에서 학습함으로써 보다 범용적인 지능을 구축하려고 한다.



Embodied Perception(체화형 인식, Embodied Perception)은 Physical AI의 핵심 개념이다. 로봇은 Camera(카메라), LiDAR, Radar(레이더), Microphone(마이크), Tactile Sensor(촉각 센서), Force Sensor(힘 센서), IMU, GNSS 등을 통해 환경 정보를 수집한다. Foundation Models는 이러한 다양한 센서 정보를 하나의 일관된 내부 표현으로 통합한다.



Multimodal Learning(멀티모달 학습, Multimodal Learning)은 이러한 통합의 핵심 기술이다. 시각 정보는 물체와 환경의 의미를 제공하고, 공간 센서는 구조 정보를 제공하며, 언어는 목표와 의도를 전달한다. 또한 로봇 내부 상태 정보는 현재 행동 가능성을 설명한다. Foundation Models는 이러한 모든 정보를 연결하여 통합적인 환경 이해를 형성한다.



World Models(세계 모델, World Models)은 Physical AI의 가장 중요한 구성 요소 중 하나이다. 세계 모델은 환경의 미래 상태를 예측하는 내부 시뮬레이터 역할을 한다. 로봇은 행동하기 전에 결과를 예측하고, 여러 행동 대안을 평가하며, 최적의 결정을 내릴 수 있다. 이는 장기 계획(Long-Horizon Planning)과 안전한 자율성을 가능하게 한다.



Predictive Intelligence(예측 지능, Predictive Intelligence)는 인간 수준 지능의 중요한 특징이다. 인간은 항상 미래를 예측하면서 행동한다. Foundation Models는 대규모 데이터로부터 환경 변화와 행동 결과를 예측하는 능력을 학습한다. 이러한 예측 능력은 자율주행, 조작, 협업, 물류, 서비스 로봇 분야에서 매우 중요하다.



Large-Scale Pretraining(대규모 사전학습, Large-Scale Pretraining)은 Physical AI의 핵심 기반이다. 대규모 언어모델이 인터넷 데이터로 학습되었듯이, Physical AI는 방대한 로봇 경험 데이터로 학습된다. 여기에는 Teleoperation Data(원격조작 데이터), Fleet Learning Data(플릿 학습 데이터), Autonomous Driving Data(자율주행 데이터), Drone Flight Data(드론 비행 데이터), Industrial Operation Logs(산업 운영 로그) 등이 포함된다.



Robot Data at Scale(대규모 로봇 데이터, Robot Data at Scale)은 Foundation Models의 연료 역할을 한다. 실제 환경은 매우 다양하며 예측하기 어렵다. 다양한 경험을 학습할수록 모델은 더 강력한 일반화 능력을 획득하게 된다.



Generalization(일반화, Generalization)은 Physical AI 연구의 핵심 목표이다. Foundation Models는 특정 작업에 종속되지 않고 다양한 작업과 환경에서 활용 가능한 지식을 학습한다. 하나의 로봇이 학습한 지식이 다른 로봇과 환경에도 적용될 수 있어야 한다.



Vision-Language-Action Models(비전-언어-행동 모델, Vision-Language-Action Models)은 Physical AI를 구현하는 핵심 구조이다. Vision은 환경 이해를 제공하고, Language는 목표와 의도를 전달하며, Action은 실제 행동을 생성한다. Foundation Models는 이 세 가지를 하나의 통합된 모델 안에서 처리한다.



Instruction-Following Robots(명령 수행 로봇, Instruction-Following Robots)는 이러한 기술의 대표적인 응용 사례이다. 인간은 자연어로 명령을 전달하고 로봇은 이를 행동으로 변환한다. "장비를 점검하라", "물건을 운반하라", "고객을 안내하라"와 같은 명령은 계획과 행동으로 자동 변환된다.



Generalist Robot Policies(범용 로봇 정책, Generalist Robot Policies)는 다양한 작업을 하나의 정책으로 수행할 수 있도록 한다. 이는 Navigation(자율주행), Manipulation(조작), Inspection(검사), Interaction(상호작용)을 모두 지원하는 범용 행동 시스템을 의미한다.



Memory Systems(기억 시스템, Memory Systems)는 장기적인 자율성을 위해 필수적이다. 로봇은 과거 경험, 사용자 선호도, 작업 이력, 환경 변화를 기억해야 한다. 이러한 기억은 개인화된 서비스와 지속적인 학습을 가능하게 한다.



Reasoning(추론, Reasoning)은 Physical AI를 기존 자동화 시스템과 구분하는 요소이다. Foundation Models는 공간 추론(Spatial Reasoning), 인과 추론(Causal Reasoning), 시간 추론(Temporal Reasoning), 상식 추론(Commonsense Reasoning)을 수행할 수 있다. 이를 통해 단순 반응형 시스템을 넘어 목표 지향적 의사결정이 가능해진다.



Digital Twin(디지털 트윈, Digital Twin)과 Simulation(시뮬레이션, Simulation)은 Foundation Models 학습을 가속화하는 핵심 기술이다. NVIDIA Isaac Sim과 같은 플랫폼은 수백만 건의 경험 데이터를 생성할 수 있으며, 실제 환경보다 안전하고 비용 효율적인 학습을 지원한다.



Simulation-to-Reality Transfer(시뮬레이션-현실 전이, Simulation-to-Reality Transfer)는 중요한 연구 분야이다. 시뮬레이션과 현실 간의 차이를 줄임으로써 실제 환경에서도 안정적인 성능을 보장해야 한다.



Edge AI(엣지 AI, Edge AI)는 Foundation Models의 실제 배포를 가능하게 한다. 학습은 대규모 GPU 클러스터에서 수행되지만 추론은 NVIDIA Jetson, Edge GPU, 산업용 컴퓨터 등에서 이루어진다. 이를 위해 Model Optimization(모델 최적화), Quantization(양자화), Pruning(가지치기), Hardware Acceleration(하드웨어 가속)이 필요하다.



Safety(안전성, Safety)는 Physical AI에서 가장 중요한 요구사항 중 하나이다. 물리 세계에서 행동하는 AI는 사람과 환경에 직접적인 영향을 줄 수 있기 때문에 위험 평가(Risk Assessment), 제약 조건 검증(Constraint Checking), 불확실성 추정(Uncertainty Estimation), 정책 검증(Policy Validation)이 필수적이다.



Human-AI Collaboration(인간-AI 협업, Human-AI Collaboration)은 미래 Physical AI의 중요한 특징이다. 로봇은 인간을 대체하는 존재가 아니라 협력 파트너로 발전할 가능성이 높다. 이를 위해서는 자연스러운 의사소통, 의도 이해, 지식 공유 능력이 필요하다.



Cross-Embodiment Intelligence(교차 구현체 지능, Cross-Embodiment Intelligence)는 장기적인 목표이다. 동일한 Foundation Model이 Humanoid Robots(휴머노이드 로봇), AMR, AGV, Autonomous Vehicles(자율주행차), Drones(드론), Industrial Robots(산업용 로봇), Healthcare Robots(의료 로봇)에 적용될 수 있어야 한다.



궁극적으로 Foundation Models for Physical AI는 미래 인공지능의 새로운 단계라고 할 수 있다. 이는 언어와 시각 중심의 AI를 넘어 실제 물리 세계와 상호작용하는 지능을 구현한다. 멀티모달 이해, 세계 모델, 범용 정책, 명령 수행, 기억, 추론, 행동 생성을 통합함으로써 미래의 Embodied AI와 Embodied AGI를 실현하는 핵심 기반 기술이 될 것으로 전망된다.
