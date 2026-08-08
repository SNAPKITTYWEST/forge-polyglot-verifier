#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Educational Demo: FORGE Multilingual Verification
教育デモ: FORGE 多言語検証
عرض تعليمي: FORGE التحقق متعدد اللغات

This demo shows how FORGE enables developers to write code in their native language
while maintaining mathematical rigor and formal verification.

このデモは、FORGEが開発者に母国語でコードを書きながら数学的厳密性と
形式検証を維持することを可能にする方法を示しています。

يوضح هذا العرض كيف يمكّن FORGE المطورين من كتابة الكود بلغتهم الأم
مع الحفاظ على الصرامة الرياضية والتحقق الرسمي.

Author: Ahmad Ali Parr
"""

import sys
sys.path.insert(0, '..')

from forge.verifier import (
    VerificationContext,
    DenseArrayVerifier,
    BooleanKernel
)


def print_header(title_en: str, title_ja: str, title_ar: str):
    """Print trilingual section header"""
    print("\n" + "=" * 80)
    print(f"🔥 {title_en}")
    print(f"🔥 {title_ja}")
    print(f"🔥 {title_ar}")
    print("=" * 80 + "\n")


def demo_1_multilingual_identifiers():
    """
    Demo 1: Multilingual Identifiers
    デモ1: 多言語識別子
    العرض 1: معرفات متعددة اللغات
    """
    print_header(
        "Demo 1: Multilingual Identifiers in Action",
        "デモ1: 多言語識別子の動作",
        "العرض 1: معرفات متعددة اللغات أثناء العمل"
    )

    # English developer
    verification_state = "active"
    print(f"[English] verification_state = {verification_state}")

    # Japanese developer (same concept, different language)
    検証状態 = "アクティブ"
    print(f"[日本語] 検証状態 = {検証状態}")

    # Arabic developer (same concept, RTL)
    حالة_التحقق = "نشط"
    print(f"[العربية] حالة_التحقق = {حالة_التحقق}")

    print("\n✅ All three variables coexist in the same Python file!")
    print("✅ 3つの変数すべてが同じPythonファイルに共存！")
    print("✅ جميع المتغيرات الثلاثة تتعايش في نفس ملف Python!")

    # They can reference the same underlying value
    VERIFICATION_STATE_ACTIVE = "active"
    print(f"\nUnified mapping:")
    print(f"  verification_state → {VERIFICATION_STATE_ACTIVE}")
    print(f"  検証状態 → {VERIFICATION_STATE_ACTIVE}")
    print(f"  حالة_التحقق → {VERIFICATION_STATE_ACTIVE}")


def demo_2_boolean_kernel():
    """
    Demo 2: Universal Boolean Algebra (NAND-only)
    デモ2: 普遍的ブール代数 (NANDのみ)
    العرض 2: الجبر المنطقي العالمي (NAND فقط)
    """
    print_header(
        "Demo 2: Boolean Logic is Language-Agnostic",
        "デモ2: ブール論理は言語に依存しない",
        "العرض 2: المنطق المنطقي لا يعتمد على اللغة"
    )

    kernel = BooleanKernel()

    # NAND is universal - works the same in any language
    a, b = 1, 0

    print(f"Input: a={a}, b={b}")
    print(f"入力: a={a}, b={b}")
    print(f"الإدخال: a={a}, b={b}")

    # English
    nand_result = kernel.nand(a, b)
    print(f"\n[English] NAND({a}, {b}) = {nand_result}")

    # Japanese (same operation)
    NAND結果 = kernel.nand(a, b)
    print(f"[日本語] NAND({a}, {b}) = {NAND結果}")

    # Arabic (same operation)
    نتيجة_NAND = kernel.nand(a, b)
    print(f"[العربية] NAND({a}, {b}) = {نتيجة_NAND}")

    print("\n✅ Mathematics is universal!")
    print("✅ 数学は普遍的です！")
    print("✅ الرياضيات عالمية!")

    # Show derived operations
    print("\nDerived operations from NAND:")
    print(f"  NOT({a}) = {kernel.not_(a)}")
    print(f"  AND({a}, {b}) = {kernel.and_(a, b)}")
    print(f"  OR({a}, {b}) = {kernel.or_(a, b)}")


def demo_3_entropy_constraint():
    """
    Demo 3: Shannon Entropy Constraint
    デモ3: シャノンエントロピー制約
    العرض 3: قيد إنتروبيا شانون
    """
    print_header(
        "Demo 3: Entropy Constraint (H ≤ 0.20 nats)",
        "デモ3: エントロピー制約 (H ≤ 0.20 ナット)",
        "العرض 3: قيد الإنتروبيا (H ≤ 0.20 ناتات)"
    )

    # Create verification context
    ctx = VerificationContext(
        agent_id="DEMO-001",
        role="🔐Proof",
        entropy=0.15,  # Within bound
        trusted=True,
        active=True
    )

    verifier = DenseArrayVerifier(ctx)

    # Test candidates with varying entropy
    candidates = [0.05, 0.12, 0.18, 0.25, 0.08, 0.15]
    print(f"Testing candidates: {candidates}")
    print(f"テスト候補: {candidates}")
    print(f"اختبار المرشحين: {candidates}")

    accepted, proofs = verifier.verify_entropy_constraint(candidates)

    print("\nResults | 結果 | النتائج:")
    for i, (orig, acc, valid) in enumerate(zip(candidates, accepted, proofs)):
        status = "✓ PASS" if valid else "✗ FAIL"
        status_ja = "✓ 合格" if valid else "✗ 不合格"
        status_ar = "✓ نجح" if valid else "✗ فشل"

        print(f"  [{i}] {orig:.2f} → {acc:.2f} | {status} | {status_ja} | {status_ar}")

    print(f"\nAccepted: {sum(proofs)}/{len(candidates)}")
    print(f"合格: {sum(proofs)}/{len(candidates)}")
    print(f"نجح: {sum(proofs)}/{len(candidates)}")


def demo_4_array_transform():
    """
    Demo 4: APL-Inspired Array Transformation
    デモ4: APLにインスパイアされた配列変換
    العرض 4: تحويل المصفوفة مستوحى من APL
    """
    print_header(
        "Demo 4: Dense Array Verification (APL-style)",
        "デモ4: 密配列検証 (APLスタイル)",
        "العرض 4: التحقق من المصفوفة الكثيفة (أسلوب APL)"
    )

    ctx = VerificationContext(
        agent_id="ARRAY-001",
        role="⚙Transform",
        entropy=0.10,
        trusted=True,
        active=True
    )

    verifier = DenseArrayVerifier(ctx)

    # Create a simple matrix
    matrix = [
        [1, 0, 1],
        [0, 1, 0],
        [1, 1, 0]
    ]

    print("Input Matrix | 入力行列 | مصفوفة الإدخال:")
    for row in matrix:
        print(f"  {row}")

    # Transform using NAND cellular automaton
    transformed = verifier.apl_transform(matrix)

    print("\nTransformed Matrix | 変換された行列 | المصفوفة المحولة:")
    for row in transformed:
        print(f"  {row}")

    # Generate proof
    proof = verifier.generate_proof_obligation(transformed)

    print("\nProof Obligation | 証明義務 | التزام الإثبات:")
    print(f"  obligation_id: {proof['obligation_id']}")
    print(f"  証明義務ID: {proof['証明義務ID']}")
    print(f"  التزام_الإثبات: {proof['التزام_الإثبات']}")
    print(f"  artifact_hash: {proof['artifact_hash']}")


def demo_5_educational_summary():
    """
    Demo 5: Educational Summary
    デモ5: 教育的まとめ
    العرض 5: الملخص التعليمي
    """
    print_header(
        "What You Just Learned",
        "学んだこと",
        "ما تعلمته للتو"
    )

    lessons = [
        {
            "en": "1. Code can be written in English, Japanese, AND Arabic simultaneously",
            "ja": "1. コードは英語、日本語、アラビア語で同時に書くことができる",
            "ar": "1. يمكن كتابة الكود بالإنجليزية واليابانية والعربية في نفس الوقت"
        },
        {
            "en": "2. Boolean algebra (NAND) works identically in all languages",
            "ja": "2. ブール代数(NAND)はすべての言語で同じように動作する",
            "ar": "2. الجبر المنطقي (NAND) يعمل بنفس الطريقة في جميع اللغات"
        },
        {
            "en": "3. Shannon entropy constraints ensure mathematical rigor",
            "ja": "3. シャノンエントロピー制約が数学的厳密性を保証する",
            "ar": "3. قيود إنتروبيا شانون تضمن الصرامة الرياضية"
        },
        {
            "en": "4. APL-style transformations provide dense, elegant operations",
            "ja": "4. APLスタイルの変換は密でエレガントな操作を提供する",
            "ar": "4. تحويلات أسلوب APL توفر عمليات كثيفة وأنيقة"
        },
        {
            "en": "5. Every operation generates cryptographic proof obligations",
            "ja": "5. すべての操作が暗号的証明義務を生成する",
            "ar": "5. كل عملية تولد التزامات إثبات تشفيرية"
        }
    ]

    for lesson in lessons:
        print(f"\n{lesson['en']}")
        print(f"{lesson['ja']}")
        print(f"{lesson['ar']}")

    print("\n" + "=" * 80)
    print("🔥 FORGE enables native multilingual reasoning")
    print("🔥 FORGEはネイティブな多言語推論を可能にする")
    print("🔥 FORGE يمكّن من الاستدلال متعدد اللغات الأصلي")
    print("=" * 80)


def main():
    """Run all educational demos"""
    print("\n" + "█" * 80)
    print("█" + " " * 78 + "█")
    print("█" + " " * 20 + "FORGE EDUCATIONAL DEMO" + " " * 36 + "█")
    print("█" + " " * 15 + "FORGE 教育デモ | FORGE العرض التعليمي" + " " * 18 + "█")
    print("█" + " " * 78 + "█")
    print("█" * 80)

    # Run demos
    demo_1_multilingual_identifiers()
    demo_2_boolean_kernel()
    demo_3_entropy_constraint()
    demo_4_array_transform()
    demo_5_educational_summary()

    print("\n✅ Educational demo complete!")
    print("✅ 教育デモ完了！")
    print("✅ اكتمل العرض التعليمي!")


if __name__ == "__main__":
    main()
