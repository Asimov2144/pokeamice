---
layout: interview-editorial
archive_type: interview_translation
interview_id: PKMN-1576
title: MPC VFX 官方专栏 2019：Francesco Pinto 与 Curtis Andrus 详解《大侦探皮卡丘》土台龟移动森林与毛发渲染管线
display_title: MPC VFX 2019：土台龟移动森林、Furtility／Hydra 毛发预览与 Sumo 次级动态工具详解
dek: 2019 年 5 月 31 日 MPC VFX 官网刊载的技术专文全本（11 段完整校译）：CG 总监 Francesco Pinto 介绍扩展 PropRig 挂接土台龟背甲山林、以 InstanceArrays 与自研 Katana 点云剔除节点驾驭 35.8 万棵树与 735 万处草丛的方案；首席软件开发工程师 Curtis Andrus 则揭秘新版 Furtility 毛发工具、借助皮克斯 USD／Hydra 将审片毛发预览从一小时缩至数秒，以及令技术动画师单镜头最多省时 3 小时的 Maya 变形器 Sumo。
original_title: 'Detective Pikachu: Bringing Pokémon to the screen'
date: '2019-05-31'
era_skin: '2019'
categories:
- 访谈翻译
- 翻译
- 官方专栏
tags:
- 访谈
- 官方专栏
- MPC
- Francesco Pinto
- Curtis Andrus
- 大侦探皮卡丘
- 土台龟
- 皮卡丘
- 视觉特效
- Hydra
- Furtility
- 宝可梦
publication: MPC VFX Official（2019-05-31）
source_kind: official_column
interviewer: MPC VFX 官方编辑部
interviewee: Francesco Pinto（MPC CG 总监）、Curtis Andrus（MPC 首席软件开发工程师）
translator: PokeAmice（对照英文原件逐段校对）
original_lang: en
translation_lang: zh-CN
source:
  title: 'Detective Pikachu: Bringing Pokémon to the screen'
  url: https://www.mpcvfx.com/en/news/detective-pikachu-bringing-pokemon-to-the-screen/
  language: en
  source_type: official_column
original_link: https://www.mpcvfx.com/en/news/detective-pikachu-bringing-pokemon-to-the-screen/
summary: 2019 年 5 月 31 日 MPC VFX 官网发布的技术解析文章，由 CG 总监 Francesco Pinto 与首席软件开发工程师 Curtis Andrus 分别回顾《大侦探皮卡丘》两大核心视效管线攻关。Francesco Pinto 阐述如何扩展自研 PropRig 系统将山峦与随动林木挂接至土台龟背甲，并结合皮克斯 InstanceArrays、自研 Culling pointCloud 节点及 RenderManFor Katana 高效处理约 35.8 万棵树、35.5 万块岩石与 735 万处草丛的庞大场景；Curtis Andrus 则重点介绍新版 Furtility 毛发与羽毛工具集、基于皮克斯 USD／Hydra 架构将动画审片与毛发动力学质检预览时间从 PRMan 的一小时压缩至数秒的突破，以及用于模拟皮肉晃动并清理穿模、单镜头最多为技术动画师节省 3 小时的 Maya 变形器 Sumo。
entities:
  people:
  - Francesco Pinto
  - Curtis Andrus
  works:
  - 大侦探皮卡丘
  - 宝可梦
workflow:
  fetch: live
  translation: manual
  proofreading: manual-verified
  published: published
parallel_items:
- original: Here Francesco Pinto, CG Supervisor and Lead Software Developer Curtis Andrus provide some insight into some of the challenges in making the world of Pokémon a reality.
  translation: 在此，CG 总监 Francesco Pinto 与首席软件开发工程师 Curtis Andrus 分享了他们在将宝可梦世界化为现实过程中所面对的部分技术挑战。
- original: Francesco Pinto, CG Supervisor “Creating the Torterra sequence was quite a challenge; it’s essentially a large moving forest environment on top of a giant turtle. To handle the large moving environment in the TOR sequence we made a couple of decisions.”
  translation: CG 总监 Francesco Pinto：“制作土台龟片段颇具挑战性；它本质上是矗立在一只巨龟背上的大型移动森林环境。为了处理土台龟（TOR）片段中的大型移动环境，我们做出了几项关键决策。”
- original: “First to address the movement of the static environment we would use our proprietary MPC PropRig system. This system is commonly used to add smaller props to characters such as Swords, Flags, but in our case it was mountains on the Torterra’s shells. The system itself is simple but we extended it slightly to allow the use of instances to populate tree’s, plants, grass, etc., and to allow the simulation of trees moving when the environment moved.
  translation: “首先，为了解决静态环境的随动问题，我们采用了 MPC 自主研发的 PropRig 系统。该系统通常用于给角色挂接刀剑、旗帜等小型道具，但在这个项目里，我们挂接的是土台龟背甲上的山峦。系统本身结构简洁，但我们对其做了小幅扩展，使其能够通过实例化对象铺设树木、植被、草丛等元素，并在环境移动时模拟树木随之晃动的动态。”
- original: Then secondly, with Torterra sequence requiring around 358,000 trees, 355,000 rocks and 7,350,000 million grass patches, we had to think about how to optimize rendering and scene expansion time, so we decided to use InstanceArrays which provided major improvements in terms of speed and versatility instead of the normal Instances.”
  translation: “其次，鉴于土台龟片段需要约 35.8 万棵树、35.5 万块岩石以及 735 万处草丛，我们必须考虑如何优化渲染和场景展开时间，因此决定改用 InstanceArrays（实例数组）替代常规实例，这在渲染速度与通用灵活性方面都带来了大幅提升。”
  note: 原文作“7,350,000 million grass patches”，按上下文数值量级应为 735 万（7,350,000）处草丛的笔误。
- original: “In addition to that we also created a new Culling pointCloud node that allowed us to make optimizations directly in Katana and allowed us to implement Pixar’s InstanceArray features into our rendering toolset and RenderManFor Katana.”
  translation: “除此之外，我们还新建了一个 Culling pointCloud（点云剔除）节点，使我们能够直接在 Katana 中进行优化，并将皮克斯（Pixar）的 InstanceArray 功能集成到了自研渲染工具集以及 RenderManFor Katana 当中。”
- original: Curtis Andrus, Lead Software Developer – “The biggest and main focus for R&D on Detective Pikachu would be Pikachu’s fur. And everything with fur is challenging, the dynamics of fluffy fur, complex feathers, long render-times, etc.”
  translation: 首席软件开发工程师 Curtis Andrus：“在《大侦探皮卡丘》项目中，研发（R&D）部门最重要、最核心的攻关重点便是皮卡丘的毛发。而凡是涉及毛发的环节都充满挑战，包括蓬松毛发的动力学解算、复杂的羽毛表现以及漫长的渲染耗时等等。”
- original: “First we adopted the latest version of our fur and grooming toolset – Furtility. The new version had many things that we were going to benefit from –improvements for driving fur with animated attributes, a new system for building feathers and significant fur render optimizations.”
  translation: “首先，我们启用了最新版毛发与梳理工具集——Furtility。新版本包含许多令我们受益匪浅的特性：改进了通过动画属性驱动毛发的能力，引入了全新的羽毛构建系统，并实现了大幅的毛发渲染优化。”
- original: Fur changes the look of animation once rendered and this is important to see throughout each review, but fully rendering each animation for every review was both time consuming and a lot of extra work for the render farm. Animators also needed to see the position of the fur when posing and presenting their work. Therefore R&D needed to provide the animation department a solution which would change the animation workflow as little as possible but provided the best results to be seen in review.
  translation: 毛发在渲染后会改变动画的最终观感，因此每次审片时都能看到毛发效果至关重要；但如果为每一次审片都把每版动画完整渲染一遍，既耗时又会给渲染农场带来大量额外负担。动画师在摆姿和展示作品时，同样需要看清毛发所处的位置。因此，研发团队需要为动画部门提供一套解决方案，在尽量不改动既有动画工作流程的前提下，让审片环节呈现出尽可能理想的效果。
- original: “After some investigation we decided to implement Pixar’s Hydra technology for previewing fur. Hydra is a high-scalability, multi-pass rendering architecture from Pixar that ships with their USD distribution.”
  translation: “经过一番调研后，我们决定引入皮克斯的 Hydra 技术来预览毛发。Hydra 是皮克斯随其 USD 发行包一同提供的高可扩展性多通道渲染架构。”
- original: “Hydra improved things in a number of ways. We built a tool to automatically display grooms in our animation dailies using Pixar’s Hydra. This provided our animators a better context when posing characters or presenting their work. We also adapted the tool to allow our Technical Animation department to quality check their fur dynamics results. Using Hydra we were able to get reasonable hair previews (with shadows, etc.) in a matter of seconds, where even a basic PRMan render would’ve taken an hour.”
  translation: “Hydra 在多个方面改善了流程。我们基于皮克斯的 Hydra 开发了一套工具，可在动画每日审片会（dailies）中自动显示毛发梳理效果，为动画师在给角色摆姿或展示成果时提供了更直观的视觉参照。我们还对该工具进行了适配，以便技术动画部门质检毛发动力学解算效果。借助 Hydra，我们只需几秒钟就能得到带阴影等要素的合格毛发预览，而过去哪怕是最基础的 PRMan 渲染也得花上一个小时。”
- original: “Another new toolset we implemented was something we call Sumo. This was essentially a Maya deformer to help simulate fat and flesh on our characters, but also clean up any intersections. We needed a faster way to simulate the jiggling and other secondary motion that the Pokémon characters would have. By using Sumo we estimated to have saved our TechAnim artists up to 3 hours per shot.”
  translation: “我们投入使用的另一套新工具名为 Sumo。它本质上是一个 Maya 变形器（deformer），用于辅助模拟角色身上的脂肪与皮肉动态，同时清理穿插穿模问题。我们需要一种更快捷的方法来模拟宝可梦角色身上的晃动及其他次级运动。据估算，使用 Sumo 后，我们为技术动画师平均每个镜头最多节省了 3 小时。”
---
