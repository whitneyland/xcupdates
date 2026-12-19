"""Entries Apple's Xcode notes omit: Swift toolchain patch changes and security content."""
import json, re, sys

F = {
    'cl': 'https://github.com/swiftlang/swift/blob/swift-6.4.4-RELEASE/CHANGELOG.md',
    '641': 'https://forums.swift.org/t/90029',
    '642': 'https://forums.swift.org/t/90337',
    '643': 'https://forums.swift.org/t/90941',
    '644': 'https://forums.swift.org/t/91745',
    'cmp642': 'https://github.com/swiftlang/swift/compare/swift-6.4.1-RELEASE...swift-6.4.2-RELEASE',
    'cmp644': 'https://github.com/swiftlang/swift/compare/swift-6.4.3-RELEASE...swift-6.4.4-RELEASE',
    'dse': 'https://forums.swift.org/t/91444',
    's27': 'https://support.apple.com/en-us/149040',
    's272': 'https://support.apple.com/en-us/149589',
    's273': 'https://support.apple.com/en-us/150150',
}
SRCL = {'cl': 'Swift CHANGELOG', '641': 'Swift 6.4.1 announcement', '642': 'Swift 6.4.2 announcement',
        '643': 'Swift 6.4.3 announcement', '644': 'Swift 6.4.4 announcement', 'cmp642': '6.4.1 → 6.4.2 compare',
        'cmp644': '6.4.3 → 6.4.4 compare', 'dse': 'Swift forums report', 's27': 'Apple security content: Xcode 27',
        's272': 'Apple security content: Xcode 27.2', 's273': 'Apple security content: Xcode 27.3'}

def segs(s):
    return [{'t': p, 'm': i % 2} for i, p in enumerate(s.split('`')) if p]

out = []
def add(i, r, k, a, t, d='', imp='', s=1, f='added', ft='', src=(), refs='', code=''):
    srcs = []
    for key in src:
        lab = SRCL[key] + (' · ' + refs if refs and key in ('641', '642', '643', '644', 'cl', 'dse') else '')
        srcs.append({'l': lab, 'h': F[key]})
    out.append({'id': 'x' + i, 'r': r, 'k': k, 'a': a, 's': s, 'ts': segs(t), 'ds': segs(d) if d else [],
                'code': code, 'ws': [], 'is': segs(imp) if imp else [], 'f': f, 'ft': ft, 'src': srcs,
                'res': None, 'intro': None,
                'q': (t + ' ' + d + ' ' + imp + ' ' + refs + ' ' + a).lower().replace('`', '')})

N64 = "Not in Apple's notes, which list Swift 6.4 for every 27.x release."
SKIP1 = "From Swift 6.4.1, which Xcode skipped. Matched to 6.4.2 by commit title."
SKIP3 = "From Swift 6.4.3, which Xcode skipped. Matched to 6.4.4 by commit title."

# Swift 6.4.0, new in Xcode 27.0 relative to 26.6 (Swift 6.3.3)
add('640a', 1, 'changed', 'Swift compiler', 'New warning when the result of a throwing unstructured `Task` is unused',
    'Applies to `Task.init`, `Task.immediate` and `Task.detached`. Diagnostic group `NoUseUnstructuredThrowingTask`.',
    'Targets with `SWIFT_TREAT_WARNINGS_AS_ERRORS = YES` can fail after the upgrade.', ft=N64, src=['cl'])
add('640b', 1, 'breaking', 'Swift compiler', 'Forward references to local variables are now checked inside closures too',
    'Some previously accepted code, such as `lazy` locals referenced before declaration, is now an error.', ft=N64, src=['cl'])
add('640c', 1, 'changed', 'Swift compiler', 'Library-evolution module interfaces use module selectors by default',
    'Opt out with `-Xfrontend -disable-module-selectors-in-module-interface`.',
    'Frameworks built for distribution emit different .swiftinterface files; consumers on older compilers may need the opt-out.', ft=N64, src=['cl'])
add('640d', 1, 'changed', 'Swift compiler', '`Span.bytes`, `MutableSpan.mutableBytes` and `OutputRawSpan.append()` are now `@unsafe`',
    'Produces diagnostics under strict memory safety checking.', ft=N64, src=['cl'])
add('640e', 1, 'new', 'Swift compiler', '`@diagnose` attribute controls warnings at source level (SE-0522)', ft=N64, src=['cl'])

# Swift 6.4.2, Xcode 27.2
add('642a', 3, 'breaking', 'Swift compiler', 'Computed properties with an `init` accessor and an initial value can no longer be marked unavailable',
    'Now an error.', ft=N64, src=['642'], refs='swift#91742')
add('642b', 3, 'breaking', 'Swift compiler', 'Structs with unavailable `init` accessors no longer get a synthesized memberwise initializer',
    'Source break for code that called the synthesized initializer.', ft=N64, src=['642'], refs='swift#91748')
add('642c', 3, 'changed', 'Swift standard library', '`Array.init(unsafeUninitializedCapacity:initializingWith:)` traps on an invalid count',
    'Previously undefined behavior. Also applies to `ContiguousArray`.', ft=N64, src=['642'], refs='swift#91690')
add('642d', 3, 'fixed', 'Swift compiler', 'Miscompile of optimized static arrays of imported C structs with trailing padding',
    ft=N64, src=['642'], refs='swift#91557')
add('642e', 3, 'fixed', 'Swift compiler', 'False runtime exclusivity violation involving `deinit`', ft=N64, src=['642'], refs='swift#91820')
add('642f', 3, 'fixed', 'Swift compiler', 'Debug builds crashed in async functions taking large SIMD parameters such as `SIMD3<Double>`',
    ft=N64, src=['642'], refs='llvm-project#14048')
add('642g', 3, 'fixed', 'Swift compiler', 'ABI issue for conformances of `@_originallyDefinedIn` types moved into their protocol\'s module',
    '`@_originallyDefinedIn` is now always printed in swiftinterfaces (swift#92065).', ft=N64, src=['642'], refs='swift#92673')
add('642h', 3, 'fixed', 'Swift compiler', '6.4 regression: `@TaskLocal` followed by another attribute failed to compile',
    ft=N64, src=['642'], refs='swift#93063', s=0)
add('642i', 3, 'fixed', 'Swift compiler', '6.4 regression in app extension availability checking', ft=N64, src=['642'], refs='swift#91750', s=0)
add('642j', 3, 'fixed', 'Swift compiler', 'Crash loading precompiled Clang modules when a directory was missing', ft=N64, src=['642'], refs='llvm-project#14045', s=0)
add('642k', 3, 'fixed', 'Debugging', 'LLDB steps through lazy library stubs on macOS 27',
    'One of seven LLDB fixes in 6.4.2 (llvm-project#13990, #14060, #14452, #14374, #14297, #14389).', ft=N64, src=['642'], refs='llvm-project#14491')
add('642l', 3, 'changed', 'Swift Package Manager', 'Enabling traits on a dependency that declares none now warns instead of failing',
    ft=N64, src=['642'], refs='spm#10584')
add('642m', 3, 'fixed', 'Swift Package Manager', '6.4 regression: two dynamic library products sharing a static product failed to build',
    ft=N64, src=['642'], refs='spm#10482')
add('642n', 3, 'fixed', 'Build system', 'Codesigning failed in cloud-synced directories', ft=N64, src=['642'], refs='swift-build#1731')
add('642o', 3, 'fixed', 'Build system', 'Builds could hang launching a process', ft=N64, src=['642'], refs='swift-build#1830', s=0)
add('641a', 3, 'fixed', 'Swift compiler', 'Alias analysis dropped writes made through pointers such as `MutableSpan`',
    'Miscompile in optimized builds.', ft=SKIP1, src=['641', 'cmp642'], refs='swift#92631')
add('641b', 3, 'fixed', 'Swift compiler', 'Loop-invariant code motion moved `store [assign]` incorrectly in release builds',
    'Linked on the forums to an `OrderedDictionary.values` miscompile (swift#91509).', ft=SKIP1, src=['641', 'cmp642'], refs='swift#92506')
add('641c', 3, 'fixed', 'Swift compiler', 'SIL verifier failure with multiple `[weak self]` closures at `-Osize` with cross-module optimization',
    ft=SKIP1, src=['641', 'cmp642'], refs='swift#92707', s=0)

# Swift 6.4.4, Xcode 27.3
add('644a', 4, 'breaking', 'Swift Package Manager', 'Target and product names "." and "..", or names containing path separators, are rejected',
    ft=N64, src=['644'], refs='spm#10762')
add('644b', 4, 'changed', 'Swift compiler', 'Using and consuming a noncopyable value in the same call is now a diagnosed error',
    'It previously crashed the compiler.', ft=N64, src=['644'], refs='swift#91544')
add('644c', 4, 'changed', 'Swift/C++ Interoperability', 'Spurious, unsuppressible `libcxxshim.modulemap` warnings removed',
    ft=N64, src=['644'], refs='swift#93968')
add('644d', 4, 'fixed', 'Swift compiler', 'Under library evolution, a nil Optional of a small `@frozen` struct could read back as `.some`',
    'A forum reply reports the original reproducer (swift#92338) still fails with Xcode 27.3\'s toolchain while passing on Linux. Unresolved in the thread as of Dec 18.',
    ft=N64, src=['644'], refs='swift#93521')
add('644e', 4, 'fixed', 'Swift compiler', 'Use-after-free copying a class reference out of a critical section ended by a releasing `Atomic` store',
    ft=N64, src=['644'], refs='swift#92756')
add('644f', 4, 'fixed', 'Swift compiler', 'Memory corruption for classes whose layout is computed at runtime', ft=N64, src=['644'], refs='swift#93870')
add('644g', 4, 'fixed', 'Swift compiler', 'Use-after-free with `try?` on a throwing getter returning a `String` field', ft=N64, src=['644'], refs='swift#93033')
add('644h', 4, 'fixed', 'Swift compiler', 'Miscompiles involving `Span`, `MutableSpan` and other lifetime-dependent types', ft=N64, src=['644'], refs='swift#93213')
add('644i', 4, 'fixed', 'Swift compiler', 'Noncopyable `deinit` skipped when consumed through a force-unwrapped Optional', ft=N64, src=['644'], refs='swift#92796')
add('644j', 4, 'fixed', 'Swift compiler', 'Memory corruption in yielding accessors and in key paths', 'Also swift#92349.', ft=N64, src=['644'], refs='swift#93491')
add('644k', 4, 'fixed', 'Swift compiler', 'Actor-isolated closures passed to `nonisolated(nonsending)` functions ran on the wrong executor',
    'Regression in optimized builds.', ft=N64, src=['644'], refs='swift#93358')
add('644l', 4, 'fixed', 'Swift runtime', 'Launch crashes back-deploying 6.4 borrowing and task cancellation shield runtime functions',
    ft=N64, src=['644'], refs='swift#92621 · swift#93651')
add('644m', 4, 'fixed', 'Swift runtime', 'Launch failure on Swift 6.0 runtime OS versions for async iterators that implement only `next(isolation:)`',
    ft=N64, src=['644'], refs='swift#93683')
add('644n', 4, 'fixed', 'Swift compiler', 'Compiler crashes in optimized builds, including one hit by swift-nio-quic',
    'Also swift#92423, #92973, #93913.', ft=N64, src=['644'], refs='swift#92230', s=0)
add('644o', 4, 'fixed', 'Swift compiler', 'Invalid swiftinterfaces generated from repeated `@available` attributes', ft=N64, src=['644'], refs='swift#93850')
add('644p', 4, 'fixed', 'Swift compiler', 'Builds using `withoutActuallyEscaping` were not reproducible', ft=N64, src=['644'], refs='swift#92802', s=0)
add('644q', 4, 'fixed', 'Swift compiler', 'Compile-time memory regression with DWARF 5 and macros', ft=N64, src=['644'], refs='swift#93759', s=0)
add('644r', 4, 'fixed', 'Swift compiler', 'Linker error with `init` accessors', ft=N64, src=['644'], refs='swift#92117', s=0)
add('644s', 4, 'fixed', 'Testing', 'Swift Testing `#expect` reported wrong values, including for negated expressions',
    ft=N64, src=['644'], refs='swift-testing#1981 · #1982')
add('644t', 4, 'new', 'Build system', '`SWIFT_DISABLE_MODULE_ONLY_ARCHS` build setting', ft=N64, src=['644'], refs='swift-build#1803', s=0)
add('644u', 4, 'fixed', 'Swift Package Manager', 'Infinite loop resolving exact versions; coverage with multiple test products',
    ft=N64, src=['644'], refs='spm#10726 · spm#10725', s=0)
add('643a', 4, 'fixed', 'Swift runtime', 'Race when metadata is first instantiated by mangled name from several threads',
    ft=SKIP3, src=['643', 'cmp644'], refs='swift#94257')
add('dse', 1, 'known', 'Swift compiler', 'Silent miscompile at `-O` and `-Osize`: a tuple returned from both arms of a do/catch in a task group child loses its first element',
    'Reproduces on Swift 6.3 through 6.4.3, so every 27.x release and Xcode 26.6 are affected. Attributed to LLVM dead store elimination, fixed upstream in llvm/llvm-project#238017. The reporter says the fix will not ship in 6.4.x.',
    f='added', ft="Not in Apple's notes. Reported on the Swift forums.", src=['dse'], refs='swift#94708')

# Security content
LATE = 'Added to Apple\'s security page on Oct 19, five weeks after release.'
def sec(i, r, a, t, cve, key, late=False):
    add(i, r, 'security', a, t, '', f='late' if late else '', ft=LATE if late else '', src=[key], refs=cve)
    out[-1]['src'][0]['l'] += ' · ' + cve
    out[-1]['code'] = cve
sec('s1', 1, 'Xcode', 'Malicious app could break out of its sandbox; fixed by enforcing library validation', 'CVE-2026-86949', 's27', True)
sec('s2', 1, 'App Store', 'App could break out of its sandbox; fixed by enforcing library validation', 'CVE-2026-86948', 's27', True)
sec('s3', 1, 'Xcode IDE', 'App could access user-sensitive data (permissions issue)', 'CVE-2026-65393', 's27')
sec('s4', 1, 'CoreSymbolication', 'Crafted binary could cause unexpected app termination', 'CVE-2026-86875', 's27', True)
sec('s5', 1, 'otool', 'Crafted binary could cause unexpected termination (out-of-bounds read)', 'CVE-2026-86874', 's27', True)
sec('s6', 3, 'CoreDevice', 'App could read arbitrary files through symlink handling', 'CVE-2026-112605', 's272')
sec('s7', 3, 'Instruments', 'App could access sensitive user data (authorization issue)', 'CVE-2026-112602', 's272')
sec('s8', 3, 'Instruments', 'App could gain root privileges (logic issue)', 'CVE-2026-112603', 's272')
sec('s9', 4, 'Xcode', 'Cloning a maliciously crafted repository could lead to remote code execution (file quarantine bypass)', 'CVE-2026-132383', 's273')
sec('s10', 4, 'Xcode Cloud', 'Authentication credentials could be sent to a server on another origin', 'CVE-2026-132384', 's273')
sec('s11', 4, 'CoreDevice', 'Application could access restricted files (permissions issue)', 'CVE-2026-145433', 's273')
out[-3]['s'] = 1

json.dump(out, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False)
print(len(out))
