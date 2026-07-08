**Volume 04. Embodied AI and Robotics**


# Chapter 05. Computer Vision for Robotics

![](images/image1.png){width="7.268055555555556in" height="7.268055555555556in"}

The **Computer Vision for Robotics** section serves as the bridge between raw visual sensing and intelligent robotic behavior. While cameras provide robots with large amounts of visual data, computer vision transforms this data into meaningful information that can be used for perception, decision-making, and action. In modern robotics, vision is often considered the most information-rich sensing modality because it allows robots to recognize objects, understand environments, estimate motion, interpret human activities, and interact intelligently with the physical world. This chapter explores how visual intelligence enables robots to perceive, reason about, and operate within complex and dynamic environments.

The section begins with **Robot Vision Foundations**, which introduces the fundamental principles of robotic vision systems. Topics include image formation, camera models, geometric transformations, calibration, feature extraction, visual representations, and image processing techniques. These foundations establish the mathematical and computational framework that allows robots to convert pixel-level observations into structured environmental information.

Building upon these foundations, **Scene Understanding** examines how robots interpret visual environments at a semantic level. Rather than simply detecting pixels or edges, robots must recognize objects, identify relationships among entities, understand spatial layouts, and infer contextual meaning. Scene understanding enables robots to answer questions such as what objects are present, where they are located, how they are related, and what actions may be possible within a particular environment.

The next topic, **Motion Perception**, focuses on how robots perceive movement. Dynamic environments contain moving humans, vehicles, animals, and other robots. Motion perception techniques such as optical flow, motion segmentation, visual odometry, and trajectory estimation allow robots to understand changes over time. This capability is essential for collision avoidance, navigation, tracking, and prediction of future environmental states.

**Visual Servoing** introduces the concept of using visual feedback directly within robot control loops. Instead of relying solely on pre-programmed trajectories, robots continuously observe their surroundings and adjust their movements in real time. Visual servoing is widely used in robotic manipulation, industrial automation, precision assembly, autonomous docking, and object grasping. It represents one of the most direct integrations of perception and action within robotic systems.

As robotics increasingly adopts foundation models and multimodal AI, **Vision-Language Models (VLMs)** become a critical component of robot intelligence. VLMs combine visual understanding with language reasoning, enabling robots to interpret instructions, answer questions about visual scenes, generate semantic descriptions, and connect perception with human communication. These models form the basis for emerging Vision-Language-Action systems that allow robots to follow natural language commands and operate in open-world environments.

The final topic, **Real-Time Robot Vision**, addresses the practical challenges of deploying vision systems in real robotic platforms. Unlike offline computer vision applications, robots must process visual information under strict constraints involving latency, computation, power consumption, reliability, and safety. Real-time vision systems utilize optimized neural networks, hardware accelerators, edge AI platforms, and efficient inference pipelines to ensure timely decision-making during operation.

Together, these six topics form a comprehensive framework for robotic visual intelligence. Robot Vision Foundations provide the fundamental sensing infrastructure. Scene Understanding extracts semantic knowledge from images. Motion Perception analyzes dynamic changes in the environment. Visual Servoing connects perception directly to robot control. Vision-Language Models enable higher-level reasoning and communication. Real-Time Robot Vision ensures that all these capabilities can operate effectively within practical robotic systems. Collectively, they transform cameras from simple image-capturing devices into intelligent perception systems that support autonomous behavior, adaptive decision-making, and embodied intelligence.

---

## How 05_Computer_Vision_for_Robotics Connects to the Rest of the Universe of AI

Within the overall structure of the **Universe of AI**, Computer Vision for Robotics occupies a central position because it connects foundational AI technologies with real-world embodied intelligence. It acts as the primary visual perception layer that enables robots to interact meaningfully with physical environments. As a result, it has deep relationships with nearly every major domain of AI and robotics.

The chapter is directly connected to **Embodied Intelligence**, **Perception-Action Loops**, and **Robot Perception**, which establish the conceptual foundations of how robots sense and interact with the world. Computer vision serves as one of the most important perception mechanisms within these frameworks, providing environmental awareness that supports intelligent action selection and adaptive behavior.

It also closely interacts with **SLAM and Mapping**. Visual observations are a primary source of information for Visual SLAM systems, enabling robots to localize themselves and construct maps of unknown environments. Scene understanding and motion perception contribute semantic and dynamic information that enhances mapping accuracy and environmental representation.

The topics of **Object Detection**, **Object Tracking**, **Segmentation**, and **Depth and 3D Vision** can be viewed as specialized extensions of computer vision. Object detection identifies relevant entities, tracking maintains object identities over time, segmentation provides pixel-level scene interpretation, and 3D vision reconstructs spatial structures. Together they expand the capabilities introduced within the computer vision module and provide increasingly sophisticated perception pipelines for autonomous systems.

Computer vision also serves as a critical input to **Path Planning** and **Robot Control**. Navigation systems rely on visual perception to identify obstacles, estimate traversable regions, and understand environmental constraints. Visual servoing directly links perception outputs to control algorithms, creating closed-loop systems that continuously adapt to changing conditions.

The relationship with **Reinforcement Learning for Robotics** and **World Models** is equally important. Reinforcement learning agents often learn directly from visual observations, while world models use visual inputs to construct predictive representations of environmental dynamics. Computer vision therefore provides the sensory foundation upon which learning and prediction mechanisms operate.

As robotics evolves toward large-scale foundation models, the connection between computer vision and **Robot Foundation Models** becomes increasingly significant. Vision-Language Models form a natural bridge between visual perception and multimodal reasoning, enabling robots to understand both images and language. These capabilities ultimately support the development of Vision-Language-Action architectures and general-purpose embodied agents.

The chapter also has strong dependencies on **Edge AI for Robotics** because real-time vision requires optimized inference on embedded computing platforms. Efficient deployment of vision models depends on advances in AI hardware, model compression, and edge inference technologies discussed elsewhere in the AI systems and infrastructure volumes.

Beyond robotics, Computer Vision for Robotics connects to broader AI disciplines including **Modern Deep Learning**, where CNNs, Transformers, self-supervised learning, representation learning, and multimodal learning provide the algorithms underlying visual perception. It also links to **LLM and Generative AI**, particularly through multimodal models, Vision-Language Models, retrieval systems, and agentic AI frameworks.

At higher levels of abstraction, computer vision contributes to **AGI and ASI** research by supporting grounded perception, physical reasoning, world understanding, and interaction with real environments. In embodied AGI systems, visual perception becomes a critical pathway through which intelligence acquires knowledge from the physical world rather than purely from text or symbolic representations.

Ultimately, Computer Vision for Robotics functions as one of the most important connecting layers in the entire AI ecosystem. It links sensing to understanding, perception to action, language to physical interaction, and artificial intelligence to the real world. Without robust computer vision, robots remain blind machines; with it, they become capable of perceiving, understanding, and intelligently operating within complex environments, making this chapter a foundational pillar of modern embodied AI and future physical intelligence systems.

## 05_Computer_Vision_for_Robotics 개요

**Computer Vision for Robotics(로봇 컴퓨터 비전)**은 원시 영상 데이터를 지능적인 로봇 행동으로 연결하는 핵심 기술 영역이다. 카메라는 로봇에게 방대한 시각 정보를 제공하지만, 컴퓨터 비전은 이러한 데이터를 해석하여 로봇이 이해하고 활용할 수 있는 의미 있는 정보로 변환한다. 현대 로봇공학에서 비전은 가장 풍부한 정보를 제공하는 센서 기술 중 하나로 간주되며, 이를 통해 로봇은 객체를 인식하고, 환경을 이해하며, 움직임을 추정하고, 인간의 행동을 해석하며, 물리적 세계와 지능적으로 상호작용할 수 있다. 이 장에서는 시각 지능이 어떻게 로봇의 인지, 판단, 행동을 가능하게 하는지를 다룬다.

먼저 **Robot Vision Foundations(로봇 비전 기초)**에서는 로봇 비전 시스템의 기본 원리를 설명한다. 영상 생성 과정, 카메라 모델, 기하학적 변환, 카메라 보정, 특징 추출, 시각적 표현 방식, 영상 처리 기법 등이 포함된다. 이러한 내용은 픽셀 수준의 데이터를 구조화된 환경 정보로 변환하는 수학적·계산적 기반을 제공한다.

다음으로 **Scene Understanding(장면 이해)**에서는 로봇이 시각 환경을 의미론적으로 해석하는 방법을 다룬다. 단순히 경계선이나 픽셀을 분석하는 것을 넘어, 객체를 인식하고 객체 간 관계를 이해하며 공간 구조를 파악하고 상황적 의미를 추론한다. 이를 통해 로봇은 무엇이 존재하는지, 어디에 있는지, 서로 어떤 관계를 가지는지, 어떤 행동이 가능한지를 이해할 수 있다.

**Motion Perception(동작 인식)**은 환경 내 움직임을 이해하는 기술을 다룬다. 실제 환경에는 사람, 차량, 동물, 다른 로봇 등 다양한 이동 객체가 존재한다. Optical Flow, Motion Segmentation, Visual Odometry, Trajectory Estimation과 같은 기술을 통해 로봇은 시간에 따른 환경 변화를 인식한다. 이는 충돌 회피, 추적, 자율주행, 미래 상태 예측에 필수적이다.

**Visual Servoing(비주얼 서보잉)**은 시각 정보를 직접 제어 루프에 활용하는 방법을 설명한다. 로봇은 사전에 정의된 경로만을 따르는 것이 아니라, 카메라로 주변을 지속적으로 관찰하며 자신의 움직임을 실시간으로 수정한다. 이 기술은 정밀 조립, 물체 파지, 자동 도킹, 산업 자동화 등 다양한 분야에서 활용된다. 이는 인지와 행동이 가장 밀접하게 결합된 대표적인 기술이다.

최근 로봇공학에서는 Foundation Model과 멀티모달 AI의 발전에 따라 **Vision-Language Models(VLMs)**의 중요성이 급격히 증가하고 있다. VLM은 시각 정보와 언어 정보를 통합하여 장면을 이해하고, 자연어 지시를 해석하며, 시각적 질문에 답하고, 환경을 설명할 수 있도록 한다. 이러한 모델은 미래의 Vision-Language-Action 시스템과 범용 로봇 지능의 핵심 구성 요소가 된다.

마지막으로 **Real-Time Robot Vision(실시간 로봇 비전)**은 실제 로봇에 비전 기술을 적용할 때 발생하는 문제를 다룬다. 로봇은 제한된 연산 자원과 전력 환경에서 낮은 지연 시간과 높은 신뢰성을 유지해야 한다. 이를 위해 최적화된 신경망, Edge AI 하드웨어, 고속 추론 엔진, 효율적인 처리 파이프라인이 활용된다.

결과적으로 이 장은 로봇 시각 지능의 전체 구조를 설명한다. Robot Vision Foundations는 기초를 제공하고, Scene Understanding은 의미를 이해하게 하며, Motion Perception은 동적 변화를 파악하게 한다. Visual Servoing은 인지와 제어를 연결하고, Vision-Language Models는 고차원적 추론과 인간과의 의사소통을 가능하게 한다. Real-Time Robot Vision은 이러한 모든 기능을 실제 시스템에서 동작하도록 만든다. 이들 기술이 결합되면서 카메라는 단순한 영상 입력 장치를 넘어 로봇의 "눈"과 "시각적 두뇌" 역할을 수행하게 된다.

---

## 05_Computer_Vision_for_Robotics가 전체 AI 구조와 연결되는 방식

AI Bible 전체 구조에서 **Computer Vision for Robotics**는 AI 기술과 실제 물리 세계를 연결하는 핵심 허브 역할을 수행한다. 이는 로봇이 환경을 인식하는 가장 중요한 수단 중 하나이며, Embodied AI의 시각적 인지 계층을 구성한다. 따라서 AI와 로봇공학의 거의 모든 주요 분야와 깊은 연관성을 가진다.

가장 먼저 이 장은 **Embodied Intelligence**, **Perception-Action Loop**, **Robot Perception**과 직접적으로 연결된다. 이들 장이 로봇의 감각과 행동의 개념적 틀을 제공한다면, Computer Vision은 그 틀 안에서 실제 시각 정보를 제공하는 핵심 센서 계층이다. 로봇은 비전을 통해 환경을 이해하고 그 결과를 기반으로 행동을 결정한다.

또한 **SLAM and Mapping**과 매우 밀접하게 연결된다. Visual SLAM은 카메라를 이용해 위치를 추정하고 지도를 생성한다. Scene Understanding은 지도에 의미 정보를 추가하며, Motion Perception은 동적 객체를 식별하여 더욱 정교한 환경 모델을 구축하도록 돕는다.

이 장은 이어지는 **Object Detection**, **Object Tracking**, **Segmentation**, **Depth and 3D Vision**의 기반이 된다. 객체 탐지는 물체를 찾고, 객체 추적은 시간에 따른 이동을 추적하며, 분할은 픽셀 수준에서 환경을 이해하게 하고, 3D 비전은 공간 구조를 재구성한다. 이들 장은 모두 Computer Vision을 기반으로 발전한 세부 기술 분야이다.

또한 **Path Planning**과 **Robot Control**에도 직접적인 영향을 준다. 경로 계획은 비전 시스템이 제공하는 장애물 정보와 주행 가능 영역 정보를 활용하며, 제어 시스템은 Visual Servoing을 통해 실시간으로 움직임을 수정한다. 따라서 비전은 계획과 제어의 핵심 입력 정보가 된다.

**Reinforcement Learning for Robotics**와 **World Models** 역시 비전에 크게 의존한다. 강화학습 에이전트는 카메라 영상을 관측값으로 활용하며, 월드 모델은 시각 데이터를 기반으로 환경의 동적 변화를 예측한다. 즉 비전은 학습과 예측을 위한 핵심 감각 채널 역할을 수행한다.

최근에는 **Robot Foundation Models**와의 연결성이 더욱 중요해지고 있다. Vision-Language Models는 시각과 언어를 결합하고, Vision-Language-Action 모델은 이를 행동으로 확장한다. 이러한 기술은 범용 로봇 정책(Generalist Robot Policies)과 Physical AI의 핵심 기반이 된다.

또한 **Edge AI for Robotics**와도 긴밀하게 연결된다. 실시간 비전은 강력한 연산 성능을 요구하기 때문에 모델 최적화, 임베디드 AI 하드웨어, 실시간 추론 기술이 필수적이다. 따라서 비전 기술은 AI 인프라 및 시스템 기술과도 직접 연결된다.

더 넓게 보면 이 장은 **Modern Deep Learning**과도 연결된다. CNN, Transformer, Self-Supervised Learning, Representation Learning, Multimodal Learning 등의 기술은 현대 컴퓨터 비전의 핵심 알고리즘이다. 또한 **LLM and Generative AI** 분야의 Multimodal Models, Agentic AI, Vision-Language Systems와도 긴밀한 관계를 가진다.

한 단계 더 나아가면 **AGI and ASI** 영역과도 연결된다. AGI가 현실 세계를 이해하고 상호작용하기 위해서는 텍스트뿐 아니라 물리적 환경에 대한 지각 능력이 필요하다. 컴퓨터 비전은 이러한 현실 세계 이해를 가능하게 하는 핵심 기술이며, Embodied AGI로 가는 중요한 경로가 된다.

결국 Computer Vision for Robotics는 전체 AI 생태계에서 **"감각(Sensing) → 이해(Understanding) → 추론(Reasoning) → 행동(Action)"**을 연결하는 중심 축이라고 할 수 있다. 이는 로봇에게 시각을 제공할 뿐만 아니라, 물리적 세계를 이해하고 상호작용할 수 있는 능력을 부여한다. 따라서 이 장은 Embodied AI, Robot Foundation Models, Physical AI, 그리고 미래 Embodied AGI를 향한 가장 중요한 기반 기술 중 하나로 위치한다.

##  

## 05.00 Robot Vision Foundations

![](images/image2.png){width="7.268055555555556in" height="7.268055555555556in"}

Robot Vision Foundations provides the fundamental principles that enable robots to perceive and interpret the visual world. Just as human vision serves as the primary source of information for understanding surroundings, robotic vision systems allow autonomous machines to observe environments, identify relevant objects, estimate spatial relationships, and support intelligent decision-making. Within the broader field of embodied AI, robot vision acts as the gateway through which visual information enters the perception-action loop, transforming raw sensor measurements into meaningful representations of the physical world.

At its core, robot vision begins with image formation. Cameras capture light reflected from objects and convert it into digital signals that can be processed by computer systems. Understanding how images are formed is essential because every visual perception task ultimately depends on the quality and characteristics of the captured image. Factors such as focal length, field of view, lens distortion, exposure settings, sensor resolution, and lighting conditions directly influence a robot's ability to perceive its environment accurately.

A central concept in robot vision is the camera model. Mathematical camera models describe how three-dimensional points in the real world are projected onto two-dimensional image planes. These models enable robots to infer spatial information from images and establish the geometric relationships necessary for navigation, manipulation, and environmental understanding. Perspective projection, intrinsic camera parameters, and extrinsic camera parameters form the foundation of visual geometry used throughout robotics.

Camera calibration is another critical component of robot vision foundations. Real-world cameras contain imperfections caused by lens distortion, manufacturing tolerances, and installation variations. Calibration procedures estimate these parameters and compensate for measurement errors. Accurate calibration is particularly important in applications such as robotic manipulation, autonomous navigation, visual localization, and augmented reality, where small perception errors can lead to significant operational failures.

Robot vision also relies heavily on image processing techniques. Raw images often contain noise, motion blur, illumination variations, shadows, reflections, and other artifacts that can reduce perception accuracy. Image processing methods such as filtering, contrast enhancement, edge detection, histogram equalization, and noise reduction help improve image quality and extract useful visual information. These techniques serve as preprocessing stages for more advanced perception algorithms.

Feature extraction represents one of the most important steps in visual perception. Rather than analyzing every pixel independently, robots identify distinctive visual features such as corners, edges, textures, and keypoints. Classical approaches include Harris corners, SIFT, SURF, and ORB features, while modern deep learning systems automatically learn hierarchical visual representations. These features provide compact descriptions of visual scenes and support tasks such as object recognition, localization, tracking, and mapping.

Visual geometry plays a crucial role in connecting images to the physical world. Through geometric relationships between multiple images, robots can estimate depth, reconstruct three-dimensional structures, and determine their own motion. Concepts such as epipolar geometry, stereo vision, triangulation, homography estimation, and perspective transformations allow robots to recover spatial information that is not directly observable from a single image.

Another important aspect of robot vision foundations is visual representation. Robots must convert large volumes of image data into structured forms that support reasoning and decision-making. Visual representations may include feature descriptors, object-centric representations, semantic maps, occupancy grids, point clouds, scene graphs, or latent embeddings generated by neural networks. The quality of these representations directly affects the performance of higher-level robotic intelligence.

Modern robot vision increasingly incorporates machine learning and deep learning methods. Convolutional Neural Networks revolutionized visual perception by enabling automatic feature learning and robust object recognition. More recently, transformer-based vision architectures, self-supervised learning methods, and foundation models have expanded the capabilities of robotic vision systems. These approaches allow robots to learn from large-scale visual datasets and generalize across diverse environments.

Sensor integration is also a foundational principle of robot vision. Cameras rarely operate in isolation within robotic systems. Instead, visual information is often combined with LiDAR, radar, IMUs, GNSS receivers, force sensors, and other sensing modalities. Multi-sensor fusion improves robustness, accuracy, and environmental understanding, particularly in challenging real-world conditions where individual sensors may fail or provide incomplete information.

Real-world robot vision systems must operate under practical constraints. They must handle changing illumination, weather conditions, occlusions, dynamic objects, limited computational resources, and real-time processing requirements. Designing robust vision systems therefore requires balancing accuracy, computational efficiency, reliability, and scalability.

Ultimately, Robot Vision Foundations establish the theoretical and practical framework upon which all higher-level robotic perception capabilities are built. Object detection, tracking, segmentation, visual SLAM, 3D reconstruction, visual servoing, autonomous navigation, and vision-language models all depend upon the principles introduced in this foundational topic. As robotics moves toward increasingly intelligent and autonomous systems, robot vision remains one of the most important technologies enabling machines to perceive, understand, and interact with the physical world.

---

# 05_00_로봇 비전 기초

## 한글 번역

로봇 비전 기초는 로봇이 시각적 세계를 인식하고 이해할 수 있도록 만드는 핵심 원리를 다루는 분야이다. 인간이 주변 환경을 이해하기 위해 시각에 크게 의존하듯이, 로봇 역시 비전 시스템을 통해 환경을 관찰하고, 객체를 식별하며, 공간적 관계를 추정하고, 지능적인 의사결정을 수행한다. Embodied AI의 관점에서 로봇 비전은 감지된 시각 정보를 인지-행동 루프로 전달하는 관문 역할을 하며, 원시 센서 데이터를 물리 세계에 대한 의미 있는 표현으로 변환한다.

로봇 비전의 출발점은 영상 형성(Image Formation)이다. 카메라는 물체에서 반사된 빛을 수집하여 디지털 영상으로 변환한다. 모든 시각 인지 과정은 결국 입력 영상에 의존하기 때문에 영상이 어떻게 생성되는지를 이해하는 것은 매우 중요하다. 초점 거리, 시야각, 렌즈 왜곡, 노출 시간, 센서 해상도, 조명 조건과 같은 요소들은 로봇의 인지 성능에 직접적인 영향을 미친다.

로봇 비전에서 가장 중요한 개념 중 하나는 카메라 모델(Camera Model)이다. 카메라 모델은 실제 세계의 3차원 점이 영상 평면의 2차원 점으로 투영되는 과정을 수학적으로 설명한다. 이를 통해 로봇은 영상으로부터 공간 정보를 추론할 수 있으며, 자율주행, 물체 조작, 환경 이해에 필요한 기하학적 관계를 계산할 수 있다. 원근 투영, 내부 파라미터, 외부 파라미터는 이러한 시각 기하학의 핵심 요소이다.

카메라 보정(Camera Calibration) 역시 중요한 기반 기술이다. 실제 카메라는 렌즈 왜곡이나 제조 오차, 설치 위치의 편차 등을 포함하고 있다. 보정 과정을 통해 이러한 오차를 추정하고 보상함으로써 보다 정확한 측정을 수행할 수 있다. 특히 로봇 조작, 자율주행, 위치 추정, 증강현실과 같은 분야에서는 작은 오차도 큰 문제를 일으킬 수 있기 때문에 정밀한 보정이 필수적이다.

로봇 비전은 다양한 영상 처리(Image Processing) 기술을 활용한다. 원본 영상에는 노이즈, 모션 블러, 조명 변화, 그림자, 반사광 등의 문제가 존재한다. 필터링, 대비 향상, 에지 검출, 히스토그램 평활화, 노이즈 제거와 같은 기법들은 영상 품질을 향상시키고 유용한 정보를 추출하는 데 도움을 준다. 이러한 과정은 고급 인지 알고리즘의 전처리 단계로 활용된다.

특징 추출(Feature Extraction)은 시각 인지의 핵심 과정 중 하나이다. 로봇은 모든 픽셀을 개별적으로 분석하기보다는 코너, 에지, 텍스처, 키포인트와 같은 특징적인 요소를 추출한다. 전통적으로는 Harris Corner, SIFT, SURF, ORB와 같은 기법이 사용되었으며, 최근에는 딥러닝 기반 모델이 계층적인 특징 표현을 자동으로 학습한다. 이러한 특징은 객체 인식, 위치 추정, 추적, 지도 생성의 기반이 된다.

시각 기하학(Visual Geometry)은 영상과 실제 세계를 연결하는 역할을 한다. 여러 장의 영상 간 기하학적 관계를 이용하여 깊이를 추정하고, 3차원 구조를 복원하며, 로봇 자신의 움직임을 계산할 수 있다. 에피폴라 기하학, 스테레오 비전, 삼각측량, 호모그래피 추정, 원근 변환 등의 개념이 여기에 포함된다.

또 다른 중요한 요소는 시각 표현(Visual Representation)이다. 로봇은 방대한 영상 데이터를 직접 활용하는 대신 구조화된 표현으로 변환하여 추론과 의사결정에 사용한다. 이러한 표현에는 특징 벡터, 객체 중심 표현, 의미 지도(Semantic Map), 점유 격자(Occupancy Grid), 포인트 클라우드, 장면 그래프, 신경망 임베딩 등이 포함된다. 표현 방식은 상위 수준 지능의 성능을 크게 좌우한다.

현대 로봇 비전은 머신러닝과 딥러닝 기술을 적극적으로 활용한다. CNN은 자동 특징 학습과 강력한 객체 인식 능력을 제공하며 컴퓨터 비전 혁명을 이끌었다. 최근에는 Vision Transformer, Self-Supervised Learning, Foundation Model 등이 등장하면서 로봇 비전의 범용성과 일반화 능력이 크게 향상되고 있다. 이를 통해 로봇은 대규모 시각 데이터를 학습하고 다양한 환경에 적응할 수 있게 되었다.

센서 융합(Sensor Fusion) 또한 로봇 비전의 중요한 기반 원리이다. 실제 로봇은 카메라만 사용하는 것이 아니라 LiDAR, Radar, IMU, GNSS, 힘 센서 등 다양한 센서를 함께 활용한다. 이러한 다중 센서 융합은 정확성과 강인성을 높이며, 개별 센서의 한계를 극복하게 해준다.

실제 환경에서 로봇 비전 시스템은 변화하는 조명, 악천후, 가림 현상, 이동 객체, 제한된 연산 자원, 실시간 처리 요구사항 등을 동시에 해결해야 한다. 따라서 비전 시스템 설계에서는 정확도뿐 아니라 계산 효율성, 신뢰성, 확장성도 함께 고려해야 한다.

결론적으로 로봇 비전 기초는 모든 고급 로봇 인지 기술의 출발점이 된다. 객체 검출, 객체 추적, 영상 분할, Visual SLAM, 3차원 재구성, 비주얼 서보잉, 자율주행, Vision-Language Model과 같은 기술들은 모두 이 장에서 다루는 기본 원리에 기반하고 있다. 미래의 Physical AI와 Embodied AI가 발전할수록 로봇 비전은 기계가 세상을 보고, 이해하고, 행동할 수 있도록 만드는 가장 핵심적인 기술 중 하나로 남게 될 것이다.

##  

## 05.01 Scene Understanding

![](images/image3.png){width="7.268055555555556in" height="7.268055555555556in"}

Scene Understanding is one of the most important capabilities in robotic vision because it enables a robot to move beyond simply seeing pixels and begin interpreting the meaning of the world around it. While basic vision systems can detect edges, colors, textures, and individual objects, scene understanding allows a robot to answer higher-level questions such as what is happening in an environment, which objects are present, how they are related to one another, and what actions can be safely or effectively performed. In the context of embodied AI, scene understanding transforms raw visual observations into semantic knowledge that supports reasoning, planning, decision-making, and autonomous behavior.

Humans naturally perform scene understanding every moment of their lives. When entering a room, a person immediately recognizes walls, doors, tables, chairs, computers, and people while simultaneously understanding their spatial arrangement and functional relationships. Robots must develop similar capabilities if they are to operate effectively in homes, factories, hospitals, warehouses, offices, public spaces, and outdoor environments. Without scene understanding, a robot may see individual objects but fail to comprehend the overall context in which those objects exist.

At the foundation of scene understanding lies visual perception. Cameras capture images containing large amounts of visual information, but these images are initially unstructured collections of pixels. Scene understanding algorithms transform this low-level information into meaningful representations by identifying objects, recognizing surfaces, estimating spatial structures, and extracting semantic relationships. The goal is not merely to identify what is visible but to understand what the observed environment means from the perspective of an intelligent agent.

Object recognition forms a core component of scene understanding. A robot must identify the categories of objects within its environment, such as humans, vehicles, furniture, tools, machinery, doors, and obstacles. Modern deep learning systems use large-scale visual datasets to learn rich object representations that allow recognition across varying viewpoints, lighting conditions, occlusions, and environmental changes. Reliable object recognition provides the building blocks for more sophisticated environmental understanding.

However, scene understanding extends beyond isolated object recognition. Robots must also understand the relationships between objects. A cup may be located on a table. A person may be standing beside a chair. A vehicle may be parked near a building. These relationships provide contextual information that helps robots interpret environmental situations. Understanding object relationships enables robots to reason about tasks, interactions, accessibility, safety constraints, and future actions.

Spatial understanding is another essential element. Robots must construct representations of three-dimensional environments from visual observations. This includes identifying floors, walls, ceilings, pathways, obstacles, open spaces, and navigable regions. Spatial understanding allows robots to determine where they can move, where objects are located, and how different regions of the environment are connected. Such knowledge is fundamental for navigation, manipulation, and autonomous decision-making.

Semantic segmentation contributes significantly to scene understanding by assigning semantic labels to individual pixels or image regions. Rather than recognizing only entire objects, segmentation enables robots to distinguish roads from sidewalks, tables from floors, humans from background structures, and machinery from surrounding equipment. This fine-grained understanding improves environmental interpretation and supports safe interaction with complex environments.

Scene understanding also incorporates contextual reasoning. Individual objects often become easier to identify when viewed within an appropriate context. For example, a stove is likely to appear in a kitchen, hospital equipment is likely to appear in medical environments, and industrial machinery is commonly found in factories. Contextual reasoning allows robots to combine visual observations with prior knowledge to improve perception accuracy and robustness.

Modern scene understanding increasingly relies on deep neural networks and transformer architectures. Convolutional Neural Networks first demonstrated remarkable success in visual recognition tasks, while Vision Transformers and multimodal foundation models have expanded the ability of robots to understand complex scenes. These models can capture long-range dependencies, semantic relationships, and contextual information across entire environments, providing a richer understanding than earlier computer vision approaches.

An emerging direction in scene understanding is the integration of vision and language. Vision-Language Models enable robots to connect visual observations with natural language descriptions and instructions. Instead of merely detecting a chair, a robot can understand that it is "a chair next to a conference table in a meeting room." This capability allows robots to communicate their observations, interpret human instructions, and participate in collaborative tasks.

Dynamic scene understanding extends these capabilities into changing environments. Real-world environments are rarely static. People move, vehicles travel, objects are relocated, and environmental conditions change continuously. Robots must therefore understand not only the current state of a scene but also how that scene evolves over time. Dynamic scene understanding supports tracking, prediction, collision avoidance, and adaptive planning.

Scene graphs provide one of the most powerful representations for scene understanding. In a scene graph, objects are represented as nodes while relationships are represented as edges connecting those nodes. This structured representation allows robots to reason about complex environments in a way that resembles human cognitive understanding. Scene graphs are increasingly used in embodied AI systems, robotic planning frameworks, and world models.

The importance of scene understanding becomes particularly evident in autonomous robotics applications. Autonomous vehicles must understand roads, traffic signs, pedestrians, vehicles, and traffic patterns. Warehouse robots must understand shelves, inventory locations, workers, and transportation routes. Service robots must recognize furniture, appliances, household objects, and human activities. Industrial robots must understand workspaces, tools, equipment, and operational constraints. In every case, successful operation depends upon accurate and reliable scene understanding.

Scene understanding also plays a critical role in higher-level cognitive systems. World models, reinforcement learning agents, robot foundation models, and embodied AGI architectures all require structured environmental representations. The quality of a robot's understanding of its surroundings directly affects its ability to learn, plan, reason, and generalize across different situations.

As robotic intelligence continues to evolve, scene understanding is becoming increasingly sophisticated. Future systems will move beyond recognizing objects and relationships toward understanding intentions, goals, social interactions, causality, and complex environmental dynamics. These advances will allow robots to interpret the world in ways that increasingly resemble human perception and cognition.

Ultimately, Scene Understanding serves as the bridge between visual perception and intelligent behavior. It transforms images into knowledge, observations into understanding, and environmental information into actionable intelligence. For embodied AI systems operating in the physical world, scene understanding is one of the most critical capabilities required for achieving robust autonomy, meaningful interaction, and long-term adaptive intelligence.

---

# 05_01_장면 이해 (Scene Understanding)

## 한글 번역

장면 이해(Scene Understanding)는 로봇 비전 분야에서 가장 중요한 능력 중 하나이다. 이는 로봇이 단순히 픽셀을 보는 수준을 넘어 주변 세계의 의미를 해석할 수 있도록 만들어 준다. 기본적인 비전 시스템이 에지, 색상, 질감, 개별 객체를 인식하는 데 집중한다면, 장면 이해는 "현재 환경에서 무엇이 일어나고 있는가?", "어떤 객체들이 존재하는가?", "객체들 사이에는 어떤 관계가 있는가?", "어떤 행동이 가능한가?"와 같은 고차원적인 질문에 답할 수 있게 한다. Embodied AI의 관점에서 장면 이해는 원시 시각 데이터를 의미적 지식으로 변환하여 추론, 계획, 의사결정, 자율 행동을 가능하게 하는 핵심 기술이다.

인간은 일상적으로 장면 이해를 수행한다. 사람이 방에 들어가면 벽, 문, 책상, 의자, 컴퓨터, 사람 등을 즉시 인식할 뿐 아니라 그것들의 공간적 배치와 기능적 관계까지 자연스럽게 이해한다. 로봇도 가정, 공장, 병원, 물류창고, 사무실, 공공장소, 실외 환경에서 효과적으로 동작하기 위해서는 이러한 능력을 갖추어야 한다. 장면 이해가 없다면 로봇은 개별 객체는 볼 수 있어도 전체 상황의 의미를 이해하지 못한다.

장면 이해의 출발점은 시각 인지이다. 카메라는 방대한 양의 시각 정보를 제공하지만, 처음에는 단순한 픽셀 집합에 불과하다. 장면 이해 알고리즘은 이러한 저수준 데이터를 의미 있는 표현으로 변환한다. 객체를 식별하고, 표면을 인식하며, 공간 구조를 추정하고, 의미적 관계를 추출함으로써 로봇은 환경의 의미를 이해하게 된다.

객체 인식(Object Recognition)은 장면 이해의 핵심 구성 요소이다. 로봇은 사람, 차량, 가구, 공구, 기계, 문, 장애물 등 다양한 객체를 식별해야 한다. 현대 딥러닝 모델은 대규모 데이터셋을 학습하여 시점 변화, 조명 변화, 가림 현상, 환경 변화에도 강인한 객체 인식 성능을 제공한다. 객체 인식은 장면 이해의 가장 기본적인 빌딩 블록 역할을 한다.

그러나 장면 이해는 단순한 객체 인식에 그치지 않는다. 객체 간 관계를 이해하는 것이 매우 중요하다. 컵은 테이블 위에 놓여 있을 수 있고, 사람은 의자 옆에 서 있을 수 있으며, 차량은 건물 근처에 주차되어 있을 수 있다. 이러한 관계는 환경의 의미를 이해하는 데 중요한 단서를 제공한다. 객체 관계 이해는 작업 수행, 접근 가능성 분석, 안전 판단, 행동 계획 수립에 활용된다.

공간 이해(Spatial Understanding) 역시 핵심 요소이다. 로봇은 시각 정보를 바탕으로 3차원 환경 구조를 파악해야 한다. 바닥, 벽, 천장, 통로, 장애물, 개방 공간 등을 구분하고 공간적 연결 관계를 이해함으로써 이동 가능 영역과 객체 위치를 판단할 수 있다. 이러한 능력은 자율주행과 로봇 조작의 기반이 된다.

의미 분할(Semantic Segmentation)은 장면 이해를 더욱 정교하게 만든다. 의미 분할은 이미지의 각 픽셀에 의미적 라벨을 부여한다. 이를 통해 로봇은 도로와 인도를 구분하고, 책상과 바닥을 구분하며, 사람과 배경을 분리할 수 있다. 이러한 세밀한 환경 이해는 안전성과 작업 정확도를 향상시킨다.

장면 이해는 문맥적 추론(Contextual Reasoning)도 포함한다. 개별 객체는 주변 환경과 함께 고려될 때 더욱 정확하게 인식된다. 예를 들어 주방에서는 가스레인지가 존재할 가능성이 높고, 병원에서는 의료 장비가 등장할 가능성이 높으며, 공장에서는 산업용 기계가 등장할 가능성이 높다. 로봇은 이러한 사전 지식과 현재 관측 정보를 결합하여 더욱 강인한 인지를 수행한다.

현대의 장면 이해는 딥러닝과 트랜스포머 기반 구조를 적극 활용한다. CNN은 시각 인식 분야의 혁신을 이끌었으며, 최근에는 Vision Transformer와 멀티모달 Foundation Model이 더욱 풍부한 장면 이해 능력을 제공하고 있다. 이러한 모델은 객체 간 장거리 관계와 환경 전반의 의미적 구조를 학습할 수 있다.

최근 중요한 발전 방향은 비전과 언어의 통합이다. Vision-Language Model은 시각 정보를 자연어와 연결한다. 단순히 "의자"를 인식하는 것을 넘어 "회의실 안 회의 테이블 옆에 있는 의자"라는 수준으로 이해할 수 있다. 이를 통해 로봇은 자신의 관측 결과를 설명하고, 인간의 명령을 해석하며, 협업 작업에 참여할 수 있다.

실제 환경은 정적이지 않기 때문에 동적 장면 이해(Dynamic Scene Understanding)도 중요하다. 사람은 이동하고, 차량은 주행하며, 물체는 위치가 바뀌고, 환경 조건도 지속적으로 변한다. 따라서 로봇은 현재 상태뿐 아니라 미래 변화까지 예측해야 한다. 이러한 능력은 객체 추적, 충돌 회피, 행동 예측, 적응형 계획 수립에 활용된다.

장면 그래프(Scene Graph)는 장면 이해를 표현하는 강력한 방법 중 하나이다. 객체를 노드로, 객체 간 관계를 엣지로 표현하여 환경을 구조화한다. 이는 인간의 인지 구조와 유사한 방식으로 환경을 이해할 수 있게 하며, Embodied AI와 World Model 시스템에서 중요한 역할을 수행한다.

자율주행차는 도로, 신호등, 보행자, 차량, 교통 흐름을 이해해야 하며, 물류 로봇은 선반, 재고, 작업자, 운송 경로를 이해해야 한다. 서비스 로봇은 가구와 가전제품, 인간의 행동을 이해해야 하며, 산업용 로봇은 작업 공간과 공구, 설비를 이해해야 한다. 이러한 모든 응용 분야의 핵심에는 장면 이해 기술이 존재한다.

또한 장면 이해는 World Model, 강화학습, Robot Foundation Model, Embodied AGI와 같은 상위 수준 지능 시스템의 기반이 된다. 로봇이 환경을 얼마나 정확하게 이해하느냐에 따라 학습, 계획, 추론, 일반화 능력이 결정된다.

미래의 장면 이해 시스템은 단순히 객체와 관계를 인식하는 수준을 넘어 의도, 목표, 사회적 상호작용, 인과관계, 복잡한 환경 역학까지 이해하게 될 것이다. 이는 로봇이 인간에 더욱 가까운 수준의 환경 인지를 수행할 수 있게 만들 것이다.

결국 장면 이해는 시각 인지와 지능적 행동을 연결하는 다리 역할을 한다. 이미지를 지식으로, 관측을 이해로, 환경 정보를 행동 가능한 지능으로 변환한다. 물리적 세계에서 동작하는 Embodied AI에게 장면 이해는 자율성, 적응성, 지능적 상호작용을 실현하기 위한 가장 핵심적인 기술 중 하나이다.

##  

## 05.02 Motion Perception

![](images/image4.png){width="7.268055555555556in" height="7.268055555555556in"}

Motion Perception is one of the most fundamental capabilities in robotic vision because the real world is inherently dynamic. Unlike static images captured in controlled environments, robots operate in environments where people walk, vehicles move, objects change positions, and the robot itself is constantly in motion. Motion perception enables a robot to understand these temporal changes and interpret how the environment evolves over time. It transforms sequences of images into meaningful representations of movement, allowing robots to estimate motion, predict future states, avoid collisions, track objects, and interact safely with dynamic environments. Within embodied AI systems, motion perception serves as a critical bridge between visual observation and intelligent action.

Human beings naturally perceive motion without conscious effort. When observing a moving car, a running person, or a falling object, the human visual system continuously analyzes temporal changes and predicts future behavior. Robots must develop similar capabilities if they are to operate effectively in homes, factories, warehouses, hospitals, public spaces, roads, and outdoor environments. Without motion perception, a robot would only understand isolated snapshots of the world and would be unable to reason about dynamic events.

At the core of motion perception lies the concept of temporal visual analysis. A single image provides information about appearance and structure, but motion can only be inferred by comparing observations across time. By analyzing how pixels, features, objects, or regions move between consecutive frames, robots can estimate the direction, speed, and trajectory of motion. This temporal dimension greatly expands the amount of information available to robotic systems.

One of the most important techniques in motion perception is optical flow. Optical flow estimates the apparent motion of pixels between consecutive images. It provides dense or sparse motion vectors that describe how visual patterns move across the image plane. Optical flow enables robots to detect moving objects, estimate ego-motion, understand scene dynamics, and identify potential obstacles. Classical approaches such as Lucas-Kanade and Horn-Schunck laid the foundation for optical flow estimation, while modern deep learning methods have significantly improved accuracy and robustness.

Motion segmentation is another key component of motion perception. In complex environments, multiple objects may move simultaneously while the robot itself is also moving. Motion segmentation separates different motion patterns and identifies regions corresponding to independently moving objects. This capability allows robots to distinguish pedestrians from vehicles, separate moving obstacles from static backgrounds, and focus attention on relevant environmental changes.

Visual odometry represents a particularly important application of motion perception. Visual odometry estimates the movement of a robot by analyzing changes in camera images over time. By tracking visual features across multiple frames, robots can estimate their position, orientation, and trajectory. Visual odometry forms a critical component of autonomous navigation systems and is widely used in mobile robots, autonomous vehicles, drones, and planetary exploration systems.

Ego-motion estimation focuses specifically on understanding the robot's own movement. When a robot moves through an environment, visual observations change not only because objects move but also because the camera itself changes position. Motion perception systems must separate environmental motion from self-motion. Accurate ego-motion estimation supports localization, mapping, navigation, and control.

Trajectory estimation extends motion analysis beyond instantaneous movement. Instead of simply identifying current motion vectors, robots attempt to estimate complete movement paths. By observing object positions over time, motion perception systems can reconstruct trajectories and predict future locations. This capability is essential for autonomous driving, warehouse automation, collaborative robotics, and human-robot interaction.

Prediction is a major objective of motion perception. Intelligent robots must not only understand what is moving but also anticipate what will happen next. A pedestrian approaching a crosswalk may enter the robot's path. A vehicle may change lanes. A worker may move into a hazardous area. Motion prediction enables proactive decision-making and significantly improves operational safety.

Motion perception also plays a critical role in object tracking. Tracking systems maintain the identities of objects as they move through an environment. While object detection identifies objects in individual frames, motion perception provides temporal continuity that allows robots to follow objects over time. Reliable tracking supports surveillance, navigation, inventory management, autonomous driving, and human-aware robotics.

Depth perception and motion perception are closely related. Motion parallax, stereo vision, and structure-from-motion techniques allow robots to recover three-dimensional information from movement. As a robot moves, objects at different distances exhibit different motion characteristics. By analyzing these differences, robots can estimate depth, reconstruct scenes, and build spatial models of their environments.

Modern motion perception increasingly relies on deep learning. Recurrent Neural Networks, Temporal Convolutional Networks, Transformers, and video foundation models can learn complex motion patterns directly from large-scale video datasets. These models capture long-term temporal dependencies and provide more robust understanding of dynamic environments than traditional handcrafted approaches.

The emergence of video-language and multimodal foundation models has further expanded the scope of motion perception. Robots can now connect observed movements with semantic descriptions and natural language instructions. Instead of merely detecting movement, robots can understand that "a worker is carrying a box toward a loading area" or "a vehicle is preparing to turn left." This higher-level interpretation supports more sophisticated reasoning and planning.

Motion perception is particularly important in autonomous vehicles. Self-driving cars continuously analyze the motion of pedestrians, cyclists, vehicles, animals, and road infrastructure. Small errors in motion estimation can lead to significant safety risks. As a result, motion perception systems in autonomous vehicles operate under extremely strict accuracy and reliability requirements.

In warehouse robotics, motion perception enables robots to navigate safely among workers and other robots. In industrial automation, it supports collaborative manipulation and dynamic assembly tasks. In drones, it provides stabilization, navigation, obstacle avoidance, and target tracking. In humanoid robots, motion perception enables social interaction, activity recognition, and adaptive behavior.

Motion perception also serves as a foundational component of higher-level cognitive systems. Reinforcement learning agents rely on motion information to understand environmental dynamics. World models use motion observations to predict future states. Robot foundation models integrate motion representations with visual, linguistic, and action information. Embodied AGI systems ultimately depend upon robust motion understanding to interact intelligently with changing physical environments.

As robotic intelligence advances, motion perception is evolving from simple motion estimation toward comprehensive dynamic scene understanding. Future systems will not only estimate movement but also understand intentions, goals, causality, social interactions, and collective behaviors. Robots will increasingly interpret why motion occurs, not merely how it occurs.

Ultimately, Motion Perception transforms visual observations into an understanding of change. It allows robots to perceive movement, estimate trajectories, predict future events, and respond intelligently to dynamic environments. In the broader architecture of embodied AI, motion perception serves as the foundation for safe autonomy, adaptive behavior, real-time decision-making, and intelligent interaction with the continuously changing physical world.

---

# 05_02_동작 인식 (Motion Perception)

## 한글 번역

동작 인식(Motion Perception)은 로봇 비전에서 가장 중요한 핵심 능력 중 하나이다. 현실 세계는 본질적으로 끊임없이 변화하며 움직인다. 사람은 걷고, 차량은 이동하며, 물체는 위치를 바꾸고, 로봇 자신도 지속적으로 움직인다. 동작 인식은 이러한 시간적 변화를 이해하고 환경이 시간에 따라 어떻게 변화하는지를 해석할 수 있도록 해준다. 이를 통해 로봇은 움직임을 추정하고, 미래 상태를 예측하며, 충돌을 회피하고, 객체를 추적하며, 동적인 환경에서 안전하게 행동할 수 있다. Embodied AI 관점에서 동작 인식은 시각 관측과 지능적 행동을 연결하는 핵심 요소이다.

인간은 자연스럽게 움직임을 인식한다. 달리는 사람, 움직이는 자동차, 떨어지는 물체를 볼 때 인간의 시각 시스템은 지속적으로 변화하는 정보를 분석하고 미래 행동을 예측한다. 로봇도 가정, 공장, 물류창고, 병원, 공공장소, 도로, 실외 환경에서 효과적으로 동작하기 위해 이러한 능력을 갖추어야 한다. 동작 인식이 없다면 로봇은 단순히 정지된 사진들의 집합만 볼 수 있을 뿐, 실제로 무엇이 일어나고 있는지는 이해하지 못한다.

동작 인식의 핵심은 시간적 시각 분석(Temporal Visual Analysis)이다. 하나의 이미지는 형태와 구조에 대한 정보를 제공하지만, 움직임은 여러 시점의 관측을 비교해야만 파악할 수 있다. 로봇은 연속된 영상 프레임 사이에서 픽셀, 특징점, 객체, 영역이 어떻게 이동하는지를 분석함으로써 이동 방향, 속도, 궤적을 추정한다.

가장 대표적인 기술은 Optical Flow(광류)이다. 광류는 연속된 두 영상 사이에서 픽셀의 겉보기 움직임을 계산한다. 이를 통해 영상 내 각 위치의 이동 벡터를 추정할 수 있다. 광류는 이동 객체 검출, 자차 운동 추정, 환경 변화 분석, 장애물 탐지 등에 널리 활용된다. Lucas-Kanade, Horn-Schunck와 같은 전통적 방법이 기반을 마련했으며, 최근에는 딥러닝 기반 광류 추정 기술이 높은 정확도를 제공하고 있다.

Motion Segmentation(동작 분할)은 복잡한 환경에서 매우 중요한 역할을 한다. 실제 환경에서는 여러 객체가 동시에 움직이며 로봇 자신도 이동한다. 동작 분할은 서로 다른 움직임 패턴을 구분하여 독립적으로 움직이는 객체를 식별한다. 이를 통해 보행자와 차량을 구분하고, 움직이는 장애물과 정적인 배경을 분리할 수 있다.

Visual Odometry(비주얼 오도메트리)는 동작 인식의 대표적인 응용 분야이다. 카메라 영상의 변화를 분석하여 로봇 자신의 이동량을 추정한다. 특징점을 지속적으로 추적함으로써 위치, 자세, 이동 경로를 계산할 수 있다. 이는 모바일 로봇, 자율주행차, 드론, 우주 탐사 로봇 등에서 핵심 기술로 사용된다.

Ego-Motion Estimation(자차 운동 추정)은 로봇 자신의 움직임을 이해하는 기술이다. 카메라가 움직이면 환경 전체가 움직이는 것처럼 보인다. 따라서 로봇은 자신의 이동에 의해 발생한 시각 변화와 실제 환경 객체의 움직임을 구분해야 한다. 이러한 능력은 위치 추정, 지도 작성, 경로 계획, 제어의 핵심 기반이 된다.

Trajectory Estimation(궤적 추정)은 단순한 순간 이동량 분석을 넘어 전체 이동 경로를 재구성한다. 객체의 위치 변화를 지속적으로 관찰함으로써 이동 경로를 추정하고 미래 위치를 예측할 수 있다. 이는 자율주행, 물류 로봇, 협동 로봇, 인간-로봇 상호작용에서 매우 중요한 기능이다.

예측(Prediction)은 동작 인식의 궁극적인 목표 중 하나이다. 지능형 로봇은 현재 무엇이 움직이고 있는지만 이해해서는 안 되며, 앞으로 무엇이 일어날지도 예측해야 한다. 횡단보도로 접근하는 보행자, 차선을 변경하려는 차량, 위험 지역으로 이동하는 작업자 등을 미리 예측함으로써 안전성과 효율성을 높일 수 있다.

동작 인식은 객체 추적(Object Tracking)의 핵심 요소이기도 하다. 객체 검출은 개별 프레임에서 객체를 찾지만, 추적은 시간에 걸쳐 동일한 객체의 정체성을 유지한다. 이를 통해 로봇은 사람, 차량, 물류 박스, 다른 로봇 등을 지속적으로 관찰하고 관리할 수 있다.

깊이 인식과 동작 인식은 밀접한 관계를 가진다. Motion Parallax, Stereo Vision, Structure-from-Motion 기법은 움직임을 활용하여 3차원 구조를 복원한다. 로봇이 이동할 때 가까운 물체와 먼 물체는 서로 다른 움직임 패턴을 보이며, 이를 분석함으로써 깊이를 추정할 수 있다.

현대의 동작 인식은 딥러닝 기술을 적극적으로 활용한다. RNN, Temporal Convolutional Network, Transformer, Video Foundation Model은 대규모 영상 데이터에서 복잡한 움직임 패턴을 학습한다. 이러한 모델은 장기적인 시간 관계를 학습하여 기존 기법보다 더욱 강인한 동적 환경 이해 능력을 제공한다.

최근에는 Video-Language Model과 멀티모달 Foundation Model이 등장하면서 동작 인식의 수준이 한 단계 높아지고 있다. 로봇은 단순히 움직임을 감지하는 것이 아니라 "작업자가 박스를 들고 적재 구역으로 이동하고 있다" 또는 "차량이 좌회전을 준비하고 있다"와 같은 의미 수준의 해석까지 수행할 수 있게 되었다.

자율주행차에서는 동작 인식이 특히 중요하다. 보행자, 자전거, 차량, 동물, 도로 인프라의 움직임을 지속적으로 분석해야 하며, 작은 오차도 심각한 사고로 이어질 수 있다. 따라서 매우 높은 정확도와 신뢰성이 요구된다.

물류 로봇은 작업자와 다른 로봇 사이를 안전하게 이동하기 위해 동작 인식을 사용한다. 산업용 로봇은 협동 작업과 동적 조립을 수행하기 위해 이를 활용한다. 드론은 자세 안정화, 장애물 회피, 목표 추적에 사용하며, 휴머노이드 로봇은 인간 행동 인식과 사회적 상호작용에 활용한다.

동작 인식은 강화학습, 월드 모델, Robot Foundation Model, Embodied AGI와 같은 상위 수준 지능 기술의 기반이 되기도 한다. 강화학습 에이전트는 환경의 동적 변화를 이해하기 위해 동작 정보를 사용하며, 월드 모델은 미래 상태를 예측하기 위해 이를 활용한다.

미래의 동작 인식은 단순한 이동량 추정을 넘어 의도, 목표, 인과관계, 사회적 상호작용, 집단 행동까지 이해하는 방향으로 발전할 것이다. 로봇은 단순히 "어떻게 움직이는가"를 넘어 "왜 움직이는가"까지 이해하게 될 것이다.

결국 동작 인식은 시각 정보를 시간적 이해로 변환하는 기술이다. 로봇이 움직임을 감지하고, 궤적을 추정하며, 미래를 예측하고, 변화하는 환경에 지능적으로 대응할 수 있도록 만든다. Embodied AI 구조에서 동작 인식은 안전한 자율성, 적응적 행동, 실시간 의사결정, 그리고 지능적 환경 상호작용을 가능하게 하는 핵심 기반 기술이다.

##  

## 05.03 Visual Servoing

![](images/image5.png){width="7.268055555555556in" height="7.268055555555556in"}

Visual Servoing is a fundamental robotics technology that directly connects perception and action through visual feedback. Unlike traditional robotic systems that rely primarily on pre-programmed trajectories or predefined coordinates, visual servoing continuously uses camera observations to guide robot motion in real time. It enables a robot to observe its environment, compare what it currently sees with what it wants to achieve, calculate the difference between the current and desired visual state, and generate control commands that reduce this error. In the broader framework of embodied intelligence, visual servoing represents one of the clearest examples of a closed-loop perception-action system, where sensing and control operate continuously together to achieve intelligent behavior.

The origins of visual servoing can be traced to industrial robotics, where robots were required to manipulate objects with high precision despite uncertainties in object locations and environmental conditions. Traditional industrial robots often depended on carefully calibrated workspaces and fixed object positions. However, real-world environments are dynamic and unpredictable. Objects may shift, humans may interact with workspaces, and sensors may introduce measurement errors. Visual servoing addresses these challenges by allowing robots to continuously adapt their movements based on live visual information.

At its core, visual servoing is a feedback control problem. The robot receives visual information from one or more cameras, extracts relevant visual features, compares these features with target features, and computes control actions that minimize the difference. This process repeats continuously at high frequency, enabling accurate and adaptive motion control. The concept is analogous to how humans use vision when reaching for an object. Rather than calculating a complete trajectory in advance, humans continuously adjust their hand movements based on what they see until the object is successfully grasped.

Visual features play a central role in visual servoing systems. These features may include points, corners, edges, contours, object centroids, geometric shapes, fiducial markers, or even semantic features extracted by deep learning models. The choice of features depends on the task and operating environment. Reliable feature extraction is essential because the quality of visual feedback directly affects control performance.

One of the most widely studied forms of visual servoing is Image-Based Visual Servoing (IBVS). In IBVS, control is performed directly in image space. The robot observes visual features in the camera image and attempts to move those features toward desired image positions. The controller does not necessarily require complete knowledge of the three-dimensional environment. Instead, it uses image coordinates as the primary feedback signal. This approach is generally robust to modeling errors and calibration inaccuracies because control is based directly on what the camera observes.

An alternative approach is Position-Based Visual Servoing (PBVS). In PBVS, the robot first estimates the three-dimensional pose of an object relative to the robot or camera. Control commands are then generated based on this estimated pose. PBVS provides explicit spatial information and often produces smoother trajectories. However, it requires accurate camera calibration and reliable three-dimensional pose estimation. Errors in pose estimation can negatively affect control performance.

Hybrid visual servoing methods combine the advantages of IBVS and PBVS. These approaches use both image-space information and three-dimensional pose information to achieve greater robustness and accuracy. Hybrid methods have become increasingly important in modern robotic systems where both visual precision and spatial awareness are required.

Camera configuration significantly influences visual servoing performance. Eye-in-hand systems place the camera directly on the robot manipulator, allowing the camera to move with the robot. This configuration provides highly relevant visual information during manipulation tasks and is commonly used in robotic assembly, object grasping, and precision positioning. Eye-to-hand systems place cameras externally within the environment, providing a broader view of the workspace. Both approaches offer distinct advantages depending on the application.

Visual servoing relies heavily on coordinate transformations and visual geometry. The robot must understand the relationship between image coordinates, camera coordinates, robot coordinates, and world coordinates. Mathematical concepts such as homogeneous transformations, Jacobian matrices, perspective projection, and pose estimation play critical roles in transforming visual observations into control actions.

The interaction matrix, often referred to as the image Jacobian, is one of the most important mathematical components in visual servoing. It describes how changes in robot motion affect visual feature positions within the image. By estimating this relationship, the controller can determine how the robot should move to reduce visual errors efficiently. Accurate Jacobian estimation contributes significantly to system stability and convergence.

Real-time performance is essential for successful visual servoing. Since the environment may change continuously, visual feedback must be processed quickly enough to support responsive control. High-speed cameras, optimized image processing pipelines, GPU acceleration, and edge AI platforms are often employed to reduce latency and improve system responsiveness.

Robotic manipulation is one of the most important application areas of visual servoing. Industrial robots use visual servoing to assemble components, insert connectors, perform welding operations, and handle parts whose positions may vary slightly between operations. Visual feedback enables these systems to achieve high precision despite uncertainty and variability.

Object grasping represents another major application. Service robots, warehouse robots, and humanoid robots often encounter objects in unpredictable orientations and locations. Visual servoing allows robots to continuously adjust their gripper positions as they approach an object, increasing grasp success rates and reducing sensitivity to perception errors.

Autonomous vehicles and mobile robots also benefit from visual servoing concepts. Lane following, docking, target tracking, corridor navigation, and visual guidance systems all rely on continuous visual feedback. Rather than following fixed trajectories, these systems adapt their motion based on observed environmental conditions.

Aerial robotics provides additional examples. Drones frequently use visual servoing for landing, inspection, formation flying, target tracking, and infrastructure monitoring. Because GPS signals may be unreliable or unavailable in some environments, visual feedback often becomes the primary source of guidance information.

Modern visual servoing increasingly incorporates deep learning and artificial intelligence. Deep neural networks can extract robust visual features, estimate object poses, predict future motion, and improve control performance under challenging environmental conditions. Foundation models and Vision-Language-Action systems are beginning to extend visual servoing beyond geometric control toward more semantic and task-oriented behaviors.

Visual servoing also plays an important role in human-robot interaction. Robots can use visual feedback to maintain safe distances from humans, track gestures, follow users, hand over objects, and collaborate within shared workspaces. These capabilities require precise and adaptive control based on continuous visual observations.

As embodied AI systems become more advanced, visual servoing is evolving from a specialized control technique into a core mechanism for intelligent interaction with the physical world. Future systems will combine geometric control, semantic understanding, world models, and predictive reasoning to achieve increasingly autonomous behavior. Robots will not only react to visual information but also anticipate future events and proactively adapt their actions.

Ultimately, Visual Servoing represents the convergence of perception and control. It transforms visual observations into continuous action, enabling robots to interact with uncertain environments in a precise, adaptive, and intelligent manner. Within the broader robotics stack, it serves as the critical bridge that connects computer vision, motion planning, manipulation, navigation, and embodied intelligence. As robots become increasingly capable and autonomous, visual servoing will remain one of the most important technologies enabling machines to see, understand, and act effectively in the real world.

---

# 05_03_비주얼 서보잉 (Visual Servoing)

## 한글 번역

비주얼 서보잉(Visual Servoing)은 시각적 피드백을 이용하여 인지와 행동을 직접 연결하는 로봇공학의 핵심 기술이다. 기존의 로봇 시스템이 사전에 정의된 경로나 좌표를 기반으로 동작하는 경우가 많았다면, 비주얼 서보잉은 카메라로 관측한 정보를 실시간으로 활용하여 로봇의 움직임을 지속적으로 조정한다. 로봇은 현재 보고 있는 상태와 목표 상태를 비교하고, 그 차이를 계산하여 오차를 줄이는 방향으로 제어 명령을 생성한다. Embodied Intelligence 관점에서 비주얼 서보잉은 감지와 행동이 하나의 폐루프(Closed Loop) 안에서 통합되는 대표적인 사례라고 할 수 있다.

비주얼 서보잉의 기원은 산업용 로봇 분야에서 찾을 수 있다. 초기 산업용 로봇은 정밀하게 보정된 작업 환경과 고정된 물체 위치를 전제로 설계되었다. 그러나 실제 환경에서는 물체 위치가 조금씩 달라지고, 작업자가 개입하며, 센서 오차가 발생한다. 비주얼 서보잉은 이러한 불확실성을 극복하기 위해 로봇이 실시간 영상 정보를 이용하여 스스로 위치와 자세를 수정하도록 만든 기술이다.

비주얼 서보잉의 핵심은 피드백 제어이다. 로봇은 카메라를 통해 시각 정보를 획득하고, 관심 있는 시각 특징을 추출한 뒤, 목표 특징과 비교하여 오차를 계산한다. 이후 제어기는 오차를 최소화하기 위한 움직임을 생성한다. 이 과정은 초당 수십에서 수백 번 반복되며 매우 정밀한 제어를 가능하게 한다. 인간이 물체를 집을 때 눈으로 위치를 계속 확인하며 손의 움직임을 수정하는 것과 동일한 원리이다.

비주얼 특징(Visual Features)은 비주얼 서보잉의 핵심 입력 정보이다. 특징은 점, 코너, 에지, 윤곽선, 물체 중심점, 기하학적 패턴, 마커 또는 딥러닝 기반의 의미적 특징일 수 있다. 어떤 특징을 선택하느냐에 따라 시스템의 안정성과 정확도가 크게 달라진다.

가장 대표적인 방식은 IBVS(Image-Based Visual Servoing)이다. IBVS에서는 카메라 영상 내의 이미지 좌표를 직접 제어 대상으로 사용한다. 로봇은 영상 속 특징점이 목표 위치로 이동하도록 자신의 움직임을 조정한다. 이 방식은 3차원 환경에 대한 완전한 모델이 필요하지 않으며, 실제 카메라가 보는 정보를 그대로 사용하기 때문에 모델 오차와 보정 오차에 강한 장점이 있다.

반면 PBVS(Position-Based Visual Servoing)는 먼저 물체의 3차원 위치와 자세를 추정한 후 이를 기반으로 제어를 수행한다. PBVS는 명확한 공간 정보를 제공하고 부드러운 경로를 생성할 수 있지만, 정확한 카메라 보정과 자세 추정이 필수적이다. 따라서 추정 오차가 발생하면 성능 저하로 이어질 수 있다.

최근에는 IBVS와 PBVS의 장점을 결합한 Hybrid Visual Servoing이 널리 연구되고 있다. 이 방식은 영상 공간 정보와 3차원 공간 정보를 동시에 활용하여 더욱 높은 안정성과 정밀도를 제공한다.

카메라 배치 방식도 중요한 요소이다. Eye-in-Hand 구조에서는 카메라가 로봇 팔 끝에 장착되어 로봇과 함께 움직인다. 이는 조립, 파지, 정밀 위치 제어에 매우 유리하다. Eye-to-Hand 구조에서는 카메라가 외부에 설치되어 작업 공간 전체를 관찰한다. 이 방식은 넓은 시야를 제공하며 다수의 객체를 동시에 관찰할 수 있다.

비주얼 서보잉은 좌표 변환과 시각 기하학에 크게 의존한다. 이미지 좌표계, 카메라 좌표계, 로봇 좌표계, 월드 좌표계 간의 관계를 정확히 이해해야 한다. 동차 변환(Homogeneous Transformation), 자코비안(Jacobian), 원근 투영(Perspective Projection), 자세 추정(Pose Estimation) 등의 개념이 핵심적으로 사용된다.

특히 이미지 자코비안(Image Jacobian)은 비주얼 서보잉의 핵심 수학적 도구이다. 이는 로봇의 움직임이 영상 내 특징점 위치에 어떤 영향을 미치는지를 나타낸다. 이를 이용하여 제어기는 오차를 줄이는 최적의 이동 방향과 속도를 계산할 수 있다.

실시간 처리 성능은 비주얼 서보잉의 성공 여부를 결정하는 중요한 요소이다. 환경은 계속 변화하기 때문에 카메라 영상 분석과 제어 계산이 매우 짧은 시간 안에 수행되어야 한다. 이를 위해 고속 카메라, GPU 가속, Edge AI 하드웨어, 최적화된 영상 처리 알고리즘이 활용된다.

산업용 로봇은 비주얼 서보잉을 이용하여 부품 조립, 커넥터 삽입, 용접, 검사 작업을 수행한다. 물체 위치가 조금씩 달라지더라도 실시간 보정을 통해 높은 정밀도를 유지할 수 있다.

물체 파지(Object Grasping)는 또 다른 중요한 응용 분야이다. 서비스 로봇, 물류 로봇, 휴머노이드 로봇은 항상 예측 불가능한 위치와 자세의 물체를 다룬다. 비주얼 서보잉은 접근 과정에서 그리퍼 위치를 지속적으로 수정하여 성공적인 파지를 가능하게 한다.

자율주행 로봇과 모바일 로봇도 비주얼 서보잉의 개념을 활용한다. 차선 추종, 도킹, 목표 추적, 복도 주행 등은 모두 시각 피드백을 이용하여 경로를 수정하는 과정이라고 볼 수 있다.

드론 분야에서도 비주얼 서보잉은 매우 중요하다. 자동 착륙, 목표 추적, 인프라 점검, 군집 비행 등에서 카메라 기반 피드백은 핵심 역할을 수행한다. 특히 GPS가 불안정한 환경에서는 시각 정보가 주요 유도 수단이 된다.

최근 비주얼 서보잉은 딥러닝과 AI 기술을 적극적으로 통합하고 있다. 신경망은 강인한 시각 특징 추출, 자세 추정, 미래 움직임 예측을 지원한다. Vision-Language-Action 모델과 Robot Foundation Model은 비주얼 서보잉을 단순한 기하학적 제어를 넘어 의미 기반 행동으로 확장하고 있다.

인간-로봇 상호작용에서도 비주얼 서보잉은 중요한 역할을 한다. 로봇은 사람의 위치를 추적하고, 제스처를 인식하며, 안전 거리를 유지하고, 물건을 전달하는 과정에서 지속적으로 시각 피드백을 활용한다.

Embodied AI 시대의 비주얼 서보잉은 단순한 제어 기법을 넘어 로봇이 물리적 세계와 상호작용하는 핵심 메커니즘으로 발전하고 있다. 미래에는 기하학적 제어, 의미 이해, 월드 모델, 예측 추론이 결합되어 더욱 지능적인 행동을 가능하게 할 것이다.

결국 비주얼 서보잉은 인지와 제어의 융합 기술이다. 시각 관측을 행동으로 직접 연결함으로써 로봇이 불확실한 환경에서도 정확하고 적응적으로 행동할 수 있도록 만든다. 로봇 기술 스택 전체에서 비주얼 서보잉은 컴퓨터 비전, 조작, 경로 계획, 자율주행, Embodied AI를 연결하는 핵심 가교 역할을 수행하며, 미래의 지능형 로봇 시스템에서 더욱 중요한 위치를 차지하게 될 것이다.

##  

## 05.04 Vision Language Models

![](images/image6.png){width="7.268055555555556in" height="7.268055555555556in"}

Vision-Language Models (VLMs) represent one of the most significant developments in modern artificial intelligence and robotics. They combine visual perception and language understanding within a unified framework, enabling machines to interpret images, understand natural language, reason about visual content, and communicate their understanding in human-readable forms. In robotics, Vision-Language Models provide a critical bridge between perception and cognition, allowing robots to move beyond recognizing objects and toward understanding environments, instructions, goals, and human intentions. Within the broader vision of Embodied AI, VLMs serve as a foundational technology that connects visual observations with semantic reasoning and intelligent action.

Traditional computer vision systems focus primarily on recognizing objects, detecting features, estimating depth, or tracking movement. While these capabilities are essential, they often lack semantic understanding. A conventional vision system may identify a chair, a table, and a laptop, but it may not understand that the laptop is on the table in a meeting room where people are preparing for a discussion. Vision-Language Models address this limitation by integrating visual information with language representations, allowing machines to understand not only what exists in an image but also what it means within a broader context.

The emergence of Vision-Language Models was driven by advances in deep learning, large-scale datasets, and transformer architectures. Earlier computer vision systems and natural language processing systems were developed separately. Visual models learned from images while language models learned from text. VLMs combine these domains by learning joint representations that connect visual concepts with linguistic concepts. Through this process, the model develops an understanding of relationships between images and language descriptions.

One of the earliest influential examples was the concept of image-caption learning. By training on millions of image-text pairs, models learned to associate visual patterns with natural language descriptions. This enabled systems to generate image captions, retrieve images from text queries, and perform visual understanding tasks without task-specific supervision. Such approaches demonstrated that visual and linguistic information could be represented within a shared semantic space.

A fundamental characteristic of Vision-Language Models is multimodal representation learning. Visual inputs and textual inputs originate from different modalities, yet VLMs learn representations that allow them to interact meaningfully. Images, videos, text, instructions, questions, and environmental observations can all be encoded into compatible latent representations. This shared representation enables cross-modal reasoning and understanding.

Modern Vision-Language Models typically consist of a visual encoder, a language model, and a fusion mechanism. The visual encoder transforms images into visual embeddings, while the language model processes textual information. The fusion mechanism integrates these representations and allows information to flow between modalities. Transformer architectures have become particularly effective for this purpose because they can model long-range relationships and complex interactions across multiple input types.

One of the most important capabilities of VLMs is visual question answering. In this task, a system observes an image and answers questions about it using natural language. Rather than merely identifying objects, the model must understand relationships, context, spatial arrangements, and often commonsense knowledge. For example, a robot may be asked, "Which object on the table can be used for writing?" The answer requires not only visual recognition but also semantic reasoning.

Image captioning represents another significant capability. VLMs can generate natural language descriptions that summarize visual scenes. In robotics, this ability enables robots to explain their observations, report environmental conditions, describe detected anomalies, and communicate findings to human operators. Such communication is particularly valuable in inspection, surveillance, healthcare, and service robotics applications.

Vision-Language Models also support visual grounding, which refers to linking language expressions with specific regions or objects within images. If a user instructs a robot to "pick up the red cup next to the laptop," the robot must identify the correct object by grounding the language instruction within the visual scene. Visual grounding is essential for natural human-robot interaction.

The role of VLMs in robotics extends beyond perception. Robots increasingly use language as a mechanism for task specification. Rather than programming explicit commands, users can provide natural language instructions. Vision-Language Models enable robots to interpret these instructions within the context of their visual observations. This significantly reduces the complexity of robot programming and makes robotic systems more accessible to non-expert users.

Recent advances have led to the development of Vision-Language-Action (VLA) models. These systems extend VLMs by directly connecting perception and language understanding to robot actions. A VLA system can observe an environment, understand a human instruction, reason about the task, and generate control actions that accomplish the goal. Such architectures are becoming central to next-generation embodied intelligence systems.

Foundation models have further accelerated the evolution of Vision-Language Models. Models trained on billions of image-text pairs develop broad knowledge about objects, activities, environments, and human behavior. This large-scale pretraining enables strong generalization across tasks and environments. Rather than training separate models for every application, a single VLM can support numerous robotic tasks through adaptation and prompting.

Scene understanding benefits significantly from Vision-Language Models. Traditional scene understanding systems focus on semantic segmentation, object detection, and spatial relationships. VLMs add a higher level of semantic interpretation by connecting visual observations with human concepts, intentions, and contextual knowledge. This allows robots to understand environments in ways that more closely resemble human reasoning.

Human-robot interaction is another area profoundly influenced by VLMs. Communication between humans and robots becomes more natural when robots can understand spoken or written instructions while simultaneously observing the environment. Users can ask questions, issue commands, request explanations, or collaborate on tasks using everyday language. This capability is crucial for service robots, healthcare assistants, educational robots, and collaborative industrial systems.

Video-based Vision-Language Models are expanding the scope of multimodal intelligence even further. Instead of analyzing individual images, these systems process temporal sequences and understand events, activities, and behaviors. Robots can interpret actions, recognize workflows, understand social interactions, and predict future events by combining visual and temporal reasoning.

Despite their remarkable capabilities, Vision-Language Models face significant challenges. They require large computational resources, massive training datasets, and careful alignment between modalities. Hallucination remains a concern, where models generate plausible but incorrect descriptions. Real-time deployment on robotic platforms also requires efficient model optimization and edge computing techniques.

Safety and reliability are especially important in robotics. Robots operating in physical environments must make decisions that affect people, equipment, and infrastructure. Therefore, VLM outputs often need to be validated through additional perception systems, world models, and safety mechanisms before actions are executed.

As research progresses, Vision-Language Models are evolving toward increasingly general forms of embodied intelligence. Future systems will integrate perception, language, reasoning, memory, planning, and action within unified architectures. Robots will be able to understand not only what they see but also why events occur, what goals should be pursued, and how actions influence future outcomes.

Ultimately, Vision-Language Models represent a transformative step in the evolution of robotic intelligence. They connect visual perception with human language, bridge sensory information with semantic understanding, and provide the cognitive foundation for natural interaction and intelligent behavior. In the emerging era of Physical AI and Embodied AGI, Vision-Language Models are expected to become one of the most important technologies enabling robots to understand, communicate, reason, and act effectively in the real world.

---

# 05_04_비전-언어 모델 (Vision-Language Models)

## 한글 번역

비전-언어 모델(Vision-Language Models, VLM)은 현대 인공지능과 로봇공학에서 가장 중요한 기술 발전 중 하나이다. VLM은 시각 인식과 언어 이해를 하나의 통합된 프레임워크 안에서 결합하여 기계가 이미지를 이해하고, 자연어를 해석하며, 시각적 내용을 추론하고, 그 결과를 인간이 이해할 수 있는 언어로 표현할 수 있도록 만든다. 로봇공학에서 VLM은 인지와 사고를 연결하는 핵심 다리 역할을 수행하며, 로봇이 단순히 객체를 인식하는 수준을 넘어 환경, 명령, 목표, 인간의 의도를 이해하도록 만든다. Embodied AI 관점에서 VLM은 시각 정보와 의미적 추론, 그리고 지능적 행동을 연결하는 핵심 기술이다.

전통적인 컴퓨터 비전 시스템은 객체 인식, 특징 검출, 깊이 추정, 움직임 추적 등에 집중하였다. 이러한 기능은 매우 중요하지만 의미적 이해 능력은 제한적이었다. 예를 들어 기존 비전 시스템은 의자, 테이블, 노트북을 인식할 수 있지만, "회의실 안에서 사람들이 회의를 준비하기 위해 노트북을 테이블 위에 놓아두었다"는 맥락적 의미까지 이해하지는 못한다. VLM은 시각 정보와 언어 표현을 통합함으로써 단순히 무엇이 존재하는지를 넘어서 그것이 어떤 의미를 가지는지를 이해하게 한다.

VLM의 등장은 딥러닝, 대규모 데이터셋, 트랜스포머 구조의 발전과 함께 이루어졌다. 과거에는 컴퓨터 비전 모델과 자연어 처리 모델이 각각 독립적으로 학습되었다. 반면 VLM은 이미지와 텍스트를 함께 학습하여 시각 개념과 언어 개념을 하나의 공통 의미 공간 안에 표현한다. 이를 통해 이미지와 언어 사이의 관계를 이해할 수 있게 된다.

초기의 대표적인 접근 방식은 이미지-캡션 학습(Image Caption Learning)이었다. 수백만 개의 이미지와 설명 문장을 함께 학습함으로써 모델은 시각 패턴과 언어 표현을 연결하는 능력을 갖추게 되었다. 이를 통해 이미지 설명 생성, 텍스트 기반 이미지 검색, 시각 이해 등의 다양한 작업이 가능해졌다.

VLM의 핵심 특징은 멀티모달 표현 학습(Multimodal Representation Learning)이다. 이미지, 영상, 텍스트, 질문, 명령, 환경 관측 정보 등 서로 다른 형태의 데이터를 하나의 공통 표현 공간으로 변환한다. 이러한 공유 표현은 서로 다른 모달리티 간의 추론과 이해를 가능하게 한다.

현대의 VLM은 일반적으로 시각 인코더(Visual Encoder), 언어 모델(Language Model), 그리고 융합 모듈(Fusion Mechanism)로 구성된다. 시각 인코더는 이미지를 임베딩으로 변환하고, 언어 모델은 텍스트를 처리한다. 융합 모듈은 두 정보를 통합하여 시각과 언어 사이의 상호작용을 가능하게 한다. 특히 Transformer 구조는 이러한 통합 작업에 매우 효과적이다.

VLM의 대표적인 능력 중 하나는 Visual Question Answering(VQA)이다. 시스템은 이미지를 관찰한 뒤 자연어 질문에 답한다. 예를 들어 "테이블 위에 있는 물체 중 글을 쓰는 데 사용할 수 있는 것은 무엇인가?"라는 질문에 답하려면 단순 객체 인식뿐 아니라 의미적 추론과 상식적 지식이 필요하다.

이미지 캡셔닝(Image Captioning) 또한 중요한 기능이다. VLM은 장면을 자연어로 설명할 수 있다. 로봇은 이를 이용하여 환경 상태를 보고하고, 이상 상황을 설명하며, 작업 결과를 인간에게 전달할 수 있다. 이는 검사 로봇, 감시 로봇, 의료 로봇, 서비스 로봇 등에서 매우 유용하다.

Visual Grounding은 언어 표현을 실제 영상 내 특정 객체와 연결하는 기술이다. 예를 들어 사용자가 "노트북 옆에 있는 빨간 컵을 집어라"라고 명령하면 로봇은 해당 컵이 무엇인지 시각적으로 찾아야 한다. 이러한 능력은 자연스러운 인간-로봇 상호작용의 핵심 요소이다.

VLM은 로봇 프로그래밍 방식 자체를 변화시키고 있다. 과거에는 상세한 명령어를 직접 프로그래밍해야 했지만, 이제는 사용자가 자연어로 작업을 지시할 수 있다. 로봇은 이를 자신의 시각 정보와 결합하여 작업을 수행한다. 이는 로봇 사용의 진입 장벽을 크게 낮춘다.

최근에는 Vision-Language-Action(VLA) 모델이 등장하고 있다. VLA는 VLM을 확장하여 시각 정보와 언어 이해를 실제 행동 생성과 직접 연결한다. 로봇은 환경을 관찰하고, 명령을 이해하고, 작업을 계획한 뒤 실제 행동을 수행할 수 있다. 이는 차세대 Embodied AI의 핵심 구조로 평가받고 있다.

Foundation Model의 발전은 VLM의 성능을 크게 향상시켰다. 수십억 개의 이미지-텍스트 쌍을 학습한 모델은 객체, 활동, 환경, 인간 행동에 대한 폭넓은 지식을 습득한다. 이를 통해 하나의 모델이 다양한 작업에 일반화될 수 있다.

장면 이해(Scene Understanding) 역시 VLM의 도움으로 크게 발전하고 있다. 기존 시스템이 객체 검출과 의미 분할에 집중했다면, VLM은 인간의 개념과 맥락 지식을 연결하여 더욱 높은 수준의 의미 이해를 제공한다. 이는 로봇이 인간과 유사한 방식으로 환경을 이해하도록 만든다.

인간-로봇 상호작용(HRI) 분야에서도 VLM은 매우 중요한 역할을 한다. 로봇은 주변 환경을 관찰하면서 동시에 사용자의 음성 또는 텍스트 명령을 이해할 수 있다. 사용자는 질문을 하거나 명령을 내리고, 로봇은 이를 자연스럽게 수행할 수 있다. 이는 서비스 로봇, 의료 보조 로봇, 교육 로봇, 협동 로봇에서 핵심 기능이 된다.

최근에는 Video-Language Model이 등장하여 정적인 이미지뿐 아니라 시간에 따른 사건과 행동도 이해할 수 있게 되었다. 이를 통해 로봇은 작업 흐름, 인간 행동, 사회적 상호작용, 미래 사건을 이해하고 예측할 수 있다.

물론 VLM에는 해결해야 할 과제도 존재한다. 대규모 연산 자원과 데이터가 필요하며, 때때로 사실과 다른 설명을 생성하는 Hallucination 문제가 발생할 수 있다. 또한 실제 로봇에 적용하기 위해서는 모델 경량화와 실시간 추론 기술이 필요하다.

특히 로봇은 실제 물리 환경에서 사람과 장비에 영향을 미치는 행동을 수행하기 때문에 안전성과 신뢰성이 매우 중요하다. 따라서 VLM의 출력은 종종 추가적인 인지 시스템, 월드 모델, 안전 검증 절차를 거쳐야 한다.

미래의 VLM은 시각, 언어, 기억, 추론, 계획, 행동을 하나의 통합 구조 안에서 처리하는 방향으로 발전할 것이다. 로봇은 단순히 무엇을 보는지 이해하는 것을 넘어 왜 그런 일이 발생하는지, 어떤 목표를 추구해야 하는지, 자신의 행동이 미래에 어떤 영향을 미치는지까지 이해하게 될 것이다.

결국 비전-언어 모델은 로봇 지능 발전의 중요한 전환점이다. 이는 시각 인식과 인간 언어를 연결하고, 감각 정보를 의미적 이해로 변환하며, 자연스러운 상호작용과 지능적 행동을 가능하게 한다. 미래의 Physical AI와 Embodied AGI 시대에서 VLM은 로봇이 세상을 이해하고, 인간과 소통하며, 추론하고, 행동하는 능력을 제공하는 가장 핵심적인 기술 중 하나가 될 것이다.

##  

## 05.05 Real Time Robot Vision

![](images/image7.png){width="7.268055555555556in" height="7.268055555555556in"}

Real-Time Robot Vision is the discipline of enabling robots to perceive, understand, and react to their environments within strict time constraints. While many computer vision algorithms can achieve high accuracy in offline environments, robots operating in the physical world must process visual information fast enough to support immediate decision-making and action. A robot that recognizes an obstacle several seconds too late may collide with it. A robot arm that detects a moving object after the object has already changed position may fail to grasp it. Therefore, real-time robot vision is not simply about visual understanding; it is about delivering visual intelligence at the speed required for safe and effective operation.

In robotic systems, perception and action are tightly coupled. Cameras continuously observe the environment while control systems continuously generate motor commands. Real-time vision serves as the bridge between these two processes. The faster and more accurately visual information can be transformed into actionable knowledge, the more capable and responsive the robot becomes. This capability is particularly important in autonomous vehicles, industrial robots, service robots, drones, warehouse robots, medical robots, and humanoid systems.

The foundation of real-time robot vision begins with image acquisition. Cameras capture visual information at a specific frame rate, often ranging from 30 frames per second to several hundred frames per second depending on the application. High-speed robotics applications such as drone navigation, industrial inspection, and robotic manipulation may require extremely high frame rates to capture rapidly changing environmental conditions. The quality, resolution, latency, and synchronization of image acquisition directly influence overall system performance.

Once images are captured, they must be processed through a perception pipeline. This pipeline typically includes image preprocessing, feature extraction, object detection, tracking, segmentation, depth estimation, scene understanding, and decision support modules. Each stage introduces computational costs and processing delays. Real-time vision systems must carefully optimize every stage to ensure that the total processing time remains within operational limits.

Latency is one of the most critical concepts in real-time robot vision. Latency refers to the delay between sensing an event and responding to it. Even highly accurate perception systems may become ineffective if latency is excessive. In safety-critical systems such as autonomous vehicles or collaborative robots, latency directly affects reaction time and operational safety. Consequently, minimizing perception latency is a major objective of system design.

Throughput is another important performance metric. Throughput describes how much visual data can be processed within a given period of time. Modern robots often employ multiple cameras, depth sensors, thermal cameras, and LiDAR systems simultaneously. Processing these large data streams requires significant computational resources. Real-time systems must maintain sufficient throughput while preserving accuracy and reliability.

Computational efficiency plays a central role in achieving real-time performance. Traditional computer vision algorithms often focused primarily on accuracy, whereas robotic systems require a balance between accuracy and execution speed. Efficient algorithms, optimized data structures, parallel processing, and hardware acceleration are commonly employed to achieve this balance. Engineers frequently evaluate trade-offs between model complexity and real-time responsiveness.

Graphics Processing Units have become essential components of modern robot vision systems. GPUs enable massive parallel computation and significantly accelerate deep learning inference. Tasks such as object detection, semantic segmentation, optical flow estimation, and vision-language processing can be executed much more efficiently using GPU architectures than traditional CPUs. As a result, GPUs are widely deployed in autonomous vehicles, intelligent robots, and edge AI systems.

Dedicated AI accelerators further improve performance. Platforms such as embedded AI processors, neural processing units, tensor processing units, and edge AI chips are specifically designed for neural network execution. These devices provide high computational performance while maintaining low power consumption, making them particularly suitable for mobile robots and autonomous platforms operating with limited energy resources.

Edge AI has become increasingly important in real-time robot vision. Rather than transmitting all visual data to cloud servers for processing, robots perform inference locally on onboard computing systems. Local processing reduces communication delays, improves reliability, enhances privacy, and supports operation in environments with limited network connectivity. Many modern robots rely heavily on edge computing architectures to achieve real-time perception.

Model optimization is another critical aspect of real-time deployment. Deep learning models often contain millions or billions of parameters. While such models may achieve excellent accuracy, they may be too computationally expensive for real-time robotic applications. Techniques such as quantization, pruning, knowledge distillation, tensor optimization, and model compression are widely used to reduce computational requirements while preserving performance.

Object detection is one of the most common real-time vision tasks. Robots continuously identify people, vehicles, tools, obstacles, products, and environmental features. Real-time detection enables navigation, manipulation, safety monitoring, and task execution. Systems must maintain high detection accuracy while operating under strict timing constraints.

Object tracking extends detection into the temporal domain. Instead of detecting objects independently in each frame, tracking systems maintain object identities across time. This allows robots to predict movement patterns, monitor dynamic environments, and support more intelligent decision-making. Tracking is widely used in surveillance, autonomous driving, warehouse automation, and collaborative robotics.

Depth perception and three-dimensional understanding are also important components of real-time vision systems. Robots must understand distances, object positions, and environmental structures to interact safely with the world. Stereo cameras, structured light systems, time-of-flight sensors, and depth estimation neural networks provide spatial information that supports navigation and manipulation.

Real-time robot vision must operate under highly variable environmental conditions. Lighting conditions change throughout the day. Shadows, reflections, weather, dust, smoke, and occlusions can significantly affect visual perception. Robust systems must maintain reliable performance despite these challenges. Adaptive algorithms, sensor fusion, and redundancy mechanisms are frequently employed to improve robustness.

Multi-sensor fusion represents a powerful approach to improving real-time perception. Visual information is combined with LiDAR, radar, IMU, GNSS, force sensors, and other sensing modalities. By integrating complementary sources of information, robots achieve higher accuracy, greater reliability, and improved situational awareness than vision alone can provide.

Autonomous vehicles provide one of the most demanding examples of real-time robot vision. Self-driving systems must detect traffic signs, pedestrians, vehicles, road boundaries, and obstacles while simultaneously predicting future behavior and planning safe actions. These tasks must often be completed within milliseconds. Failure to meet timing requirements can have severe consequences.

Industrial robotics also relies heavily on real-time vision. Robotic assembly systems must identify components, verify alignment, guide manipulation, and inspect product quality while maintaining high production throughput. Real-time vision enables flexible automation and adaptive manufacturing processes.

Service robots, medical robots, warehouse robots, agricultural robots, and drones all depend on real-time visual perception. Whether delivering packages, assisting patients, harvesting crops, inspecting infrastructure, or navigating crowded environments, these systems require rapid and reliable understanding of continuously changing surroundings.

Recent developments in foundation models and multimodal AI are expanding the capabilities of real-time vision systems. Vision Transformers, Vision-Language Models, World Models, and Vision-Language-Action architectures are increasingly being adapted for deployment in robotic environments. The challenge is to preserve advanced reasoning capabilities while meeting strict real-time requirements.

The future of real-time robot vision will likely involve highly integrated perception architectures that combine sensing, reasoning, prediction, planning, and action within unified frameworks. Advances in edge computing, AI accelerators, distributed robotics, and embodied intelligence will continue to reduce latency and improve responsiveness. Robots will become capable of understanding increasingly complex environments while reacting with near-human speed and adaptability.

Ultimately, Real-Time Robot Vision transforms visual perception from a passive observation process into an active component of intelligent behavior. It ensures that robots not only see and understand their environments but also respond quickly enough to interact safely, effectively, and autonomously with the dynamic physical world. As robotics advances toward Physical AI and Embodied AGI, real-time vision will remain one of the most critical technologies enabling intelligent machines to operate successfully in real-world environments.

---

# 05_05_실시간 로봇 비전 (Real-Time Robot Vision)

## 한글 번역

실시간 로봇 비전(Real-Time Robot Vision)은 로봇이 제한된 시간 안에 환경을 인식하고 이해하며 즉각적으로 반응할 수 있도록 하는 기술 분야이다. 많은 컴퓨터 비전 알고리즘이 오프라인 환경에서는 높은 정확도를 제공할 수 있지만, 실제 물리적 환경에서 동작하는 로봇은 의사결정과 행동을 수행하기 위해 시각 정보를 매우 빠르게 처리해야 한다. 장애물을 몇 초 늦게 인식한 로봇은 충돌할 수 있고, 움직이는 물체를 늦게 감지한 로봇 팔은 파지에 실패할 수 있다. 따라서 실시간 로봇 비전은 단순한 시각 인식 기술이 아니라, 필요한 시점에 필요한 정보를 제공하는 시각 지능 기술이라고 할 수 있다.

로봇 시스템에서는 인지와 행동이 긴밀하게 연결되어 있다. 카메라는 지속적으로 환경을 관찰하고, 제어 시스템은 지속적으로 모터 명령을 생성한다. 실시간 비전은 이 둘을 연결하는 핵심 역할을 수행한다. 시각 정보가 얼마나 빠르고 정확하게 행동 가능한 정보로 변환되는가에 따라 로봇의 반응성과 지능 수준이 결정된다. 이러한 능력은 자율주행차, 산업용 로봇, 서비스 로봇, 드론, 물류 로봇, 의료 로봇, 휴머노이드 로봇 등 거의 모든 현대 로봇 시스템에서 필수적이다.

실시간 로봇 비전의 시작은 영상 획득(Image Acquisition)이다. 카메라는 초당 수십 장에서 수백 장의 영상을 획득한다. 드론 비행, 산업 검사, 고속 조작과 같은 응용 분야에서는 매우 높은 프레임 속도가 요구된다. 카메라의 해상도, 프레임 속도, 지연 시간, 센서 동기화 성능은 전체 시스템 성능에 직접적인 영향을 미친다.

획득된 영상은 다양한 처리 단계를 거친다. 일반적인 비전 파이프라인에는 영상 전처리, 특징 추출, 객체 검출, 객체 추적, 영상 분할, 깊이 추정, 장면 이해, 의사결정 지원 모듈 등이 포함된다. 각 단계는 계산 비용과 처리 지연을 발생시키기 때문에 전체 파이프라인을 최적화하는 것이 중요하다.

실시간 비전에서 가장 중요한 개념 중 하나는 지연 시간(Latency)이다. 지연 시간은 센서가 정보를 획득한 시점과 로봇이 반응하는 시점 사이의 시간 차이를 의미한다. 아무리 정확한 인지 시스템이라도 지연 시간이 길다면 실제 환경에서는 쓸모가 없을 수 있다. 특히 자율주행차나 협동 로봇과 같은 안전 필수 시스템에서는 지연 시간이 곧 안전성과 직결된다.

처리량(Throughput) 또한 중요한 지표이다. 처리량은 일정 시간 동안 얼마나 많은 데이터를 처리할 수 있는지를 나타낸다. 현대 로봇은 여러 대의 RGB 카메라, 깊이 카메라, 열화상 카메라, LiDAR 등을 동시에 사용한다. 따라서 막대한 양의 데이터를 처리할 수 있는 높은 처리량이 요구된다.

계산 효율성은 실시간 성능 확보의 핵심 요소이다. 과거의 컴퓨터 비전 연구는 정확도 향상에 집중했지만, 로봇 시스템은 정확도와 속도의 균형이 중요하다. 이를 위해 효율적인 알고리즘, 병렬 처리, 최적화된 데이터 구조, 하드웨어 가속 기술이 적극적으로 활용된다.

GPU는 현대 실시간 비전 시스템의 핵심 하드웨어가 되었다. GPU는 대규모 병렬 연산을 수행할 수 있어 객체 검출, 의미 분할, 광류 추정, VLM 추론 등의 작업을 빠르게 처리한다. 자율주행차와 AI 로봇 대부분이 GPU 기반 아키텍처를 채택하는 이유도 여기에 있다.

최근에는 AI 전용 가속기(AI Accelerator)가 더욱 중요해지고 있다. NPU, TPU, Edge AI Processor와 같은 장치는 딥러닝 추론에 최적화되어 있으며, 낮은 전력 소비와 높은 성능을 동시에 제공한다. 이는 모바일 로봇과 배터리 기반 플랫폼에 특히 유리하다.

Edge AI는 실시간 비전의 핵심 아키텍처로 자리 잡고 있다. 모든 데이터를 클라우드로 전송하여 처리하는 대신, 로봇 내부에서 직접 추론을 수행한다. 이를 통해 통신 지연을 줄이고, 네트워크 장애에 영향을 받지 않으며, 개인정보 보호와 안정성을 향상시킬 수 있다.

실시간 환경에서는 모델 최적화도 필수적이다. 최신 딥러닝 모델은 수백만에서 수십억 개의 파라미터를 포함하기 때문에 그대로 사용하면 실시간 동작이 어렵다. 양자화(Quantization), 프루닝(Pruning), 지식 증류(Knowledge Distillation), 텐서 최적화, 모델 압축 기술 등을 활용하여 성능 저하를 최소화하면서 계산량을 줄인다.

객체 검출은 실시간 비전의 대표적인 응용 분야이다. 로봇은 사람, 차량, 도구, 장애물, 상품 등을 지속적으로 탐지해야 한다. 이러한 정보는 자율주행, 조작, 안전 관리, 작업 수행에 활용된다.

객체 추적은 검출 결과를 시간 축으로 확장한 기술이다. 동일한 객체를 여러 프레임에 걸쳐 추적함으로써 이동 경로를 분석하고 미래 행동을 예측할 수 있다. 이는 감시 시스템, 자율주행, 물류 자동화, 협동 로봇에서 널리 사용된다.

실시간 비전은 3차원 공간 이해도 포함한다. 로봇은 물체와 환경까지의 거리를 이해해야 하며, 이를 위해 스테레오 카메라, 구조광 센서, ToF 센서, 깊이 추정 신경망 등을 활용한다. 이러한 정보는 자율주행과 조작 작업의 기반이 된다.

실제 환경은 매우 복잡하다. 조명 변화, 그림자, 반사광, 비, 눈, 안개, 먼지, 연기, 가림 현상 등은 비전 성능에 큰 영향을 미친다. 따라서 실시간 비전 시스템은 이러한 환경 변화에도 강인하게 동작해야 한다.

이를 위해 다중 센서 융합(Multi-Sensor Fusion)이 널리 활용된다. 카메라 데이터와 LiDAR, Radar, IMU, GNSS, 힘 센서 등의 정보를 통합함으로써 정확도와 신뢰성을 향상시킬 수 있다. 실제 자율주행 시스템과 고급 로봇 대부분은 이러한 센서 융합 구조를 사용한다.

자율주행차는 실시간 비전이 가장 극단적으로 요구되는 분야 중 하나이다. 교통 표지판, 보행자, 차량, 차선, 장애물을 수 밀리초 내에 인식하고 미래 행동까지 예측해야 한다. 타이밍을 놓치면 심각한 사고로 이어질 수 있다.

산업용 로봇 역시 실시간 비전에 크게 의존한다. 조립, 검사, 위치 정렬, 품질 관리 작업은 모두 빠르고 정확한 시각 피드백을 필요로 한다. 실시간 비전은 유연 생산과 스마트 제조의 핵심 기술이다.

서비스 로봇, 의료 로봇, 물류 로봇, 농업 로봇, 드론 역시 모두 실시간 시각 인지를 기반으로 동작한다. 물건 배송, 환자 보조, 작물 수확, 시설 점검, 군집 비행과 같은 작업은 지속적인 환경 이해와 즉각적인 반응을 요구한다.

최근에는 Foundation Model과 멀티모달 AI가 실시간 비전 분야에도 적용되고 있다. Vision Transformer, Vision-Language Model, World Model, Vision-Language-Action 모델은 더욱 높은 수준의 이해와 추론 능력을 제공한다. 다만 이러한 고차원적 추론을 실시간으로 수행하는 것이 현재 연구의 중요한 과제이다.

미래의 실시간 로봇 비전은 센싱, 추론, 예측, 계획, 행동을 하나의 통합 구조 안에서 처리하게 될 것이다. Edge AI, AI 가속기, 분산 로봇 시스템, Embodied Intelligence 기술의 발전에 따라 지연 시간은 더욱 감소하고 반응성은 향상될 것이다. 로봇은 인간에 가까운 속도와 적응성을 갖추며 복잡한 환경을 이해하고 행동하게 될 것이다.

결국 실시간 로봇 비전은 시각 인지를 단순한 관찰 과정이 아니라 지능적 행동의 핵심 요소로 변화시키는 기술이다. 로봇이 단순히 보는 것을 넘어 이해하고, 충분히 빠르게 반응하며, 안전하고 자율적으로 행동할 수 있도록 만든다. Physical AI와 Embodied AGI 시대로 나아갈수록 실시간 로봇 비전은 가장 중요한 핵심 기반 기술 중 하나로 자리 잡게 될 것이다.
