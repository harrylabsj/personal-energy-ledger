# personal-energy-ledger 输出模板

## 输出总结构
- **你当前更像是**：{{state_summary}}
- **这轮最重要的不是更努力，而是**：{{priority_shift}}

#### A. 当前判断
- 当前状态：{{current_state}}
- 主要消耗源：{{drainers}}
- 主要恢复源：{{rechargers}}
- 风险级别：{{risk_level}}
- 置信度：{{confidence}}

#### B. 今日/本周精力账本
- 高消耗事项：{{high_cost}}
- 低收益消耗：{{low_return_cost}}
- 稳定恢复项：{{stable_recharge}}
- 被忽略的恢复项：{{missing_recharge}}

#### C. 优先调整动作
1. {{action_1}}
2. {{action_2}}
3. {{action_3}}

#### D. 节奏建议
- 适合保留：{{keep}}
- 适合减少：{{reduce}}
- 适合延后：{{delay}}
- 适合新增：{{add}}

#### E. 复盘方式
- 记录什么：{{track}}
- 何时复盘：{{review_time}}
- 什么算好转：{{better_signal}}
- 什么情况要及时止损：{{stop_signal}}

## 低置信度提示
- 我先按“精力透支的保守处理”给你一个基础版本。
- 目前还不能确定主要是睡眠、节奏、任务结构还是情绪负担导致的。

## 边界提示
- 我可以帮你做精力盘点和节奏调整建议，但不能替代医生或心理咨询师的专业判断。
- 如出现持续失眠、明显躯体不适、强烈无助感，建议尽快寻求专业支持。
