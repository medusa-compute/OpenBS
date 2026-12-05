---
marp: true
theme: default
paginate: true
size: 16:9
style: |
  section {
    font-family: 'Inter', 'Helvetica Neue', Arial, sans-serif;
    color: #0F172A;
    background-color: #FFFFFF;
    padding: 36px 48px 44px 48px;
    font-size: 20px;
  }
  h1 {
    font-size: 28px;
    font-weight: 800;
    color: #0F172A;
    border-bottom: 2px solid #E2E8F0;
    padding-bottom: 10px;
    margin-bottom: 18px;
  }
  .grid-2 {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 24px;
  }
  .grid-65-35 {
    display: grid;
    grid-template-columns: 62% 35%;
    gap: 3%;
  }
  .card-hero {
    background: #DBEAFE;
    border: 2px solid #1D4ED8;
    border-radius: 8px;
    padding: 16px 20px;
  }
  .card-alert {
    background: #FEE2E2;
    border: 2px solid #DC2626;
    border-radius: 8px;
    padding: 16px 20px;
  }
  .card-ok {
    background: #DCFCE7;
    border: 2px solid #15803D;
    border-radius: 8px;
    padding: 16px 20px;
  }
  .card-dim {
    background: #F1F5F9;
    border: 1.5px solid #94A3B8;
    color: #64748B;
    border-radius: 8px;
    padding: 12px 18px;
  }
---

# BLUF: [Module A] achieved [3.8×] speedup, but [HBM bank conflict] blocks 64-node scaling

<div class="grid-2">
<div class="card-hero">

**1. Key Takeaways This Week**
- **Accomplishment:** Completed `[FP8 datapath]`; sustains **450 MHz (78% peak BW)**.
- **Roadblock:** Scaling drops at 64 nodes due to **HBM bank hash collision**.
- **Decision Needed:** Approve **Option A (Hardware XOR Swizzler)** vs. **Option B**.

</div>
<div>

**2. Action-Item Scorecard**
| Promised Task | Status | Evidence |
| :--- | :--- | :--- |
| 1. Out-of-Order Sampler | 🟢 **Done** | Slide 2 (+3.8×) |
| 2. Large Graph Eval | 🟡 **70%** | ETA: Wednesday |
| 3. 64-Node Scaling | 🔴 **Blocked** | Slide 3 Root Cause |

</div>
</div>

---

# Executive Summary: [System] eliminates [HBM stalls] to achieve [71×] speedup

<div class="card-alert" style="margin-bottom: 10px;">
<strong>1. PROBLEM:</strong> Existing GPU accelerators utilize <strong>&lt; 0.9%</strong> of peak HBM bandwidth once graphs exceed L2 cache.
</div>

<div class="card-dim" style="margin-bottom: 10px; color: #0F172A;">
<strong>2. KEY INSIGHT:</strong> <strong>[Structural Property]</strong> confines state dependencies to a local window, enabling stateless decomposition.
</div>

<div class="card-hero" style="margin-bottom: 10px;">
<strong>3. KEY MECHANISM:</strong> Co-designs (a) <strong>Stateless Out-of-Order Sampler</strong> and (b) <strong>Shared Bit-Group Datapath (II = 1)</strong>.
</div>

<div class="card-ok">
<strong>4. KEY RESULTS:</strong> <strong>71.0×</strong> faster than SOTA GPU (geomean <strong>18.4×</strong>) &bull; <strong>3.4×</strong> energy eff. &bull; Only <strong>1.92%</strong> area overhead.
</div>

---

# Walkthrough: How [Ours] processes a 4-element 3-bit vector in 1 cycle

**Toy Input:** `X = [ 5 (101b), 2 (010b), 7 (111b), 1 (001b) ]`

<div class="grid-2" style="margin-top: 14px;">
<div class="card-alert">

**❌ Baseline Packed Execution (4 Cycles)**
1. `Cycle 1:` Shift & Mask Elem 0 $\rightarrow$ **[Stall]**
2. `Cycle 2:` Sign-Extend Elem 1 $\rightarrow$ **[Stall]**
3. `Cycle 3:` Unpack Elems 2 & 3 $\rightarrow$ **[Stall]**
4. `Cycle 4:` SIMD Multiply-Add $\rightarrow$ **[Done]**
- **68% of cycles wasted** on bit-manipulation.

</div>
<div class="card-ok">

**✅ Our Bit-Group Execution (1 Cycle)**
1. `Cycle 1 (Pipelined, II = 1):`
   - Crossbar routes all four `3-bit` slices in parallel
   - Shared LUT-DSP array computes 4 products
   - V-Notch Adder Tree reduces sum in same cycle
- **4.0× higher throughput**, zero extra instructions.

</div>
</div>
