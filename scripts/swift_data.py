"""Data for the What's new in Swift page: Swift 6.4.0 to 6.4.4, baseline 6.3.3.

Run: python3 -I swift_data.py
Writes ../data/swift.json.
Every entry comes from a source listed in SRC, with the PR, issue or proposal it cites.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'data', 'swift.json')

FORUM = 'https://forums.swift.org/t/'
SRC = {
    '633': ('Swift 6.3.3 announcement', FORUM + '87888'),
    'blog': ('Swift 6.4 released', 'https://www.swift.org/blog/swift-6.4-released/'),
    'cl': ('Swift CHANGELOG', 'https://github.com/swiftlang/swift/blob/swift-6.4.4-RELEASE/CHANGELOG.md'),
    'evo': ('Swift Evolution dashboard', 'https://www.swift.org/swift-evolution/#?version=6.4'),
    'spm': ('SwiftPM 6.4 release notes', 'https://docs.swift.org/latest/documentation/packagemanagerdocs/6.4/'),
    '641': ('Swift 6.4.1 announcement', FORUM + '90029'),
    '642': ('Swift 6.4.2 announcement', FORUM + '90337'),
    '643': ('Swift 6.4.3 announcement', FORUM + '90941'),
    '644': ('Swift 6.4.4 announcement', FORUM + '91745'),
    'dev641': ('Swift 6.4.1 development thread', FORUM + '89684'),
    'cmp642': ('6.4.1 → 6.4.2 compare', 'https://github.com/swiftlang/swift/compare/swift-6.4.1-RELEASE...swift-6.4.2-RELEASE'),
    'cmp644': ('6.4.3 → 6.4.4 compare', 'https://github.com/swiftlang/swift/compare/swift-6.4.3-RELEASE...swift-6.4.4-RELEASE'),
    'dse': ('Swift forums report', FORUM + '91444'),
    'static': ('Swift forums report', FORUM + '89913'),
    'winarm': ('Swift forums report', FORUM + '89613'),
}

REPO = {
    'swift': 'swiftlang/swift', 'llvm-project': 'swiftlang/llvm-project', 'spm': 'swiftlang/swift-package-manager',
    'swift-build': 'swiftlang/swift-build', 'swift-foundation': 'swiftlang/swift-foundation',
    'corelibs-foundation': 'swiftlang/swift-corelibs-foundation', 'swift-testing': 'swiftlang/swift-testing',
    'string-processing': 'swiftlang/swift-experimental-string-processing',
    'libdispatch': 'swiftlang/swift-corelibs-libdispatch', 'installer-scripts': 'swiftlang/swift-installer-scripts',
}
ISSUES = {'swift#94708', 'swift#92379', 'swift-build#1764', 'spm#10006', 'spm#9620', 'spm#10060'}
EVO = 'https://github.com/swiftlang/swift-evolution/blob/main/proposals/'
SE = {
    '0493': '0493-defer-async.md', '0494': '0494-add-is-identical-methods.md', '0498': '0498-runtime-demangle.md',
    '0499': '0499-support-non-copyable-simple-protocols.md', '0502': '0502-exclude-private-from-memberwise-init.md',
    '0503': '0503-suppressed-associated-types.md', '0504': '0504-task-cancellation-shields.md',
    '0506': '0506-advanced-observation-tracking.md', '0507': '0507-borrow-accessors.md',
    '0508': '0508-array-expression-trailing-closures.md', '0509': '0509-swift-sboms-via-swiftpm.md',
    '0511': '0511-swiftpm-add-target-plugin.md',
    '0514': '0514-hashable-conformance-for-dictionarykeys-collectionofone-emptycollection.md',
    '0516': '0516-borrowing-sequence.md', '0517': '0517-uniquebox.md', '0518': '0518-tilde-sendable.md',
    '0519': '0519-ref-mutableref-types.md', '0520': '0520-discardableresult-task-initializers.md',
    '0521': '0521-improved-optional-opaque-and-any.md', '0522': '0522-source-warning-control.md',
    '0523': '0523-hashable-unownedtask-executor.md', '0524': '0524-span-temporary-allocation.md',
    '0525': '0525-rawspan-safe-loading-api.md', '0527': '0527-rigidarray-uniquearray.md',
    '0528': '0528-noncopyable-continuation.md', '0530': '0530-async-result-support.md',
    '0532': '0532-optional-noncopyable-improvements.md',
}
OTHER = {
    'ST-0021': EVO + 'testing/0021-targeted-interoperability-swift-testing-and-xctest.md',
    'ST-0022': EVO + 'testing/0022-customtestreflectable.md',
    'ST-0023': EVO + 'testing/0023-attachments-transferable.md',
    'ST-0024': EVO + 'testing/0024-per-test-case-repetitions.md',
    'SF-0023': 'https://github.com/swiftlang/swift-foundation/blob/main/Proposals/0023-progress-manager.md',
}


def ref_url(ref):
    if ref.startswith('SE-'):
        return EVO + SE[ref[3:]]
    if ref in OTHER:
        return OTHER[ref]
    repo, num = ref.split('#')
    kind = 'issues' if ref in ISSUES else 'pull'
    return 'https://github.com/%s/%s/%s' % (REPO[repo], kind, num)


def segs(s):
    return [{'t': p, 'm': i % 2} for i, p in enumerate(s.split('`')) if p]


items = []


def add(i, r, k, a, t, d='', imp='', s=1, src=(), refs=(), res=None, intro=None, code=''):
    refs = list(refs)
    srcs = []
    for n, key in enumerate(src):
        label, url = SRC[key]
        if n == 0 and refs:
            label += ' · ' + ' · '.join(refs)
        srcs.append({'l': label, 'h': url})
    for ref in refs:
        srcs.append({'l': ref, 'h': ref_url(ref)})
    plain = lambda x: x.replace('`', '')
    items.append({
        'id': i, 'r': r, 'k': k, 'a': a, 's': s,
        'ts': segs(t), 'ds': segs(d) if d else [], 'is': segs(imp) if imp else [],
        'ws': [], 'code': code, 'f': '', 'ft': '', 'src': srcs, 'res': res, 'intro': intro,
        'q': ' '.join(plain(x) for x in (t, d, imp, ' '.join(refs), a, code) if x).lower(),
    })


RELEASES = [
    {'v': '6.3.3', 'date': '6/30/26', 'tag': 'swift-6.3.3-RELEASE', 'xcode': '26.6', 'post': SRC['633'][1]},
    {'v': '6.4.0', 'date': '9/15/26', 'tag': 'swift-6.4.0-RELEASE', 'xcode': '27.0, 27.1', 'post': SRC['blog'][1]},
    {'v': '6.4.1', 'date': '10/13/26', 'tag': 'swift-6.4.1-RELEASE', 'xcode': None, 'post': SRC['641'][1]},
    {'v': '6.4.2', 'date': '10/30/26', 'tag': 'swift-6.4.2-RELEASE', 'xcode': '27.2', 'post': SRC['642'][1]},
    {'v': '6.4.3', 'date': '11/20/26', 'tag': 'swift-6.4.3-RELEASE', 'xcode': None, 'post': SRC['643'][1]},
    {'v': '6.4.4', 'date': '12/16/26', 'tag': 'swift-6.4.4-RELEASE', 'xcode': '27.3', 'post': SRC['644'][1]},
]

# ---------------------------------------------------------------- Swift 6.4.0
R = 1
# Language and concurrency
add('640-defer-async', R, 'new', 'Concurrency', '`defer` blocks can call `async` functions',
    'The `defer` body runs with the isolation of its enclosing scope and is awaited to completion before the scope exits.',
    src=['cl', 'blog'], refs=['SE-0493'],
    code='func example() async {\n  let resource = getResource()\n  defer { await resource.cleanup() }\n  try resource.doSomething()\n}')
add('640-shield', R, 'new', 'Concurrency', '`withTaskCancellationShield` runs cleanup work that task cancellation cannot interrupt',
    'Inside the shield `Task.isCancelled` is false, so cleanup that checks for cancellation still runs to completion. Combines with async `defer` for guaranteed cleanup.',
    src=['cl', 'blog'], refs=['SE-0504'],
    code='Task.isCancelled // true\nwithTaskCancellationShield {\n  Task.isCancelled // false\n  cleanup()\n}')
add('640-diagnose', R, 'new', 'Diagnostics', '`@diagnose` attribute sets warning behavior in source',
    '`@diagnose(GroupID, as: error|warning|ignored)` overrides a warning group for the lexical scope of the declaration, with an optional `reason:` string. Previously the experimental feature `SourceWarningControl`.',
    src=['cl', 'blog'], refs=['SE-0522'],
    code='@diagnose(DeprecatedDeclaration, as: warning, reason: "Must maintain compatibility until end of release cycle")\nfunc bridgeToLegacySystem() {\n  oldAPI()\n}')
add('640-optional-some', R, 'new', 'Language', 'Optional `some` and `any` types no longer need parentheses',
    'Write `some Rocket?` instead of `(some Rocket)?`.', src=['blog'], refs=['SE-0521'])
add('640-assoc-noncopyable', R, 'new', 'Language', 'Associated types can be declared `~Copyable` or `~Escapable`',
    'Conforming types may then satisfy them with noncopyable or nonescapable types.',
    'The experimental `SuppressedAssociatedTypes` feature is deprecated and source-incompatible with this design. The compiler warns with migration help.',
    src=['cl'], refs=['SE-0503'])
add('640-tilde-sendable', R, 'new', 'Concurrency', '`~Sendable` explicitly suppresses `Sendable` conformance',
    'Prevents automatic `Sendable` inference on a type. Unlike other ways of marking a type non-`Sendable`, it has no inheritance impact: subclasses can still be marked `Sendable`.',
    src=['cl'], refs=['SE-0518'])
add('640-task-unused', R, 'changed', 'Diagnostics', 'Unused results of throwing unstructured tasks now warn',
    '`Task.init`, `Task.immediate`, `Task.detached` and similar now use typed throws and warn when a throwing task\'s result is not stored. Diagnostic group `NoUseUnstructuredThrowingTask`.',
    'Targets that treat warnings as errors can fail to build after the upgrade.',
    src=['cl'], refs=['SE-0520'])
add('640-forward-ref', R, 'breaking', 'Language', 'Forward references to local variables are now rejected inside closures too',
    'A `lazy` local, or a local with a macro that moves its initializer into an accessor, can no longer reference a later local from a closure. Closures also can no longer reference a later local computed variable. Shadowing in closures now matches shadowing outside them.',
    src=['cl'],
    code='func foo() {\n  lazy var x = { y } // error: use of local variable \'y\' before its declaration\n  let y = 0\n}')
add('640-anyappleos', R, 'new', 'Language', '`anyAppleOS` availability covers every Apple platform from version 26.0',
    'Applies to macOS, iOS, tvOS, watchOS and visionOS. A platform-specific version listed alongside it takes precedence for that platform.',
    src=['cl'], code='if #available(anyAppleOS 26.0, macOS 26.4, *) {\n  // macOS 26.4 and version 26 of all other Apple OSes\n}')
add('640-memberwise', R, 'changed', 'Language', 'Memberwise initializers leave out less accessible properties that have initial values',
    'Applies up to `internal`. Adding `private var z = 0` to a struct no longer forces its memberwise initializer to be `private`. A compatibility overload keeps the old signature working until a future language mode.',
    src=['evo'], refs=['SE-0502'])
add('640-array-trailing', R, 'new', 'Language', 'Trailing closures can follow array and dictionary types in expressions',
    '`[String] { "a" }` calls `init(_:)` with a trailing closure.', s=0, src=['evo'], refs=['SE-0508'])
add('640-borrow-accessors', R, 'new', 'Language', '`borrow` and `mutate` accessors expose a property\'s storage without copying',
    'Lets you read or update a `Span` or `InlineArray` through a property.', src=['blog'], refs=['SE-0507'])
add('640-module-iface', R, 'changed', 'Compiler', 'Library-evolution module interfaces use module selectors by default',
    'Flags previously used to work around name collisions are disabled in this configuration and can be removed.',
    'Opt out with `-Xfrontend -disable-module-selectors-in-module-interface` in `OTHER_SWIFT_FLAGS`.', src=['cl'])

# Standard library
add('640-span-unsafe', R, 'changed', 'Standard library', '`Span.bytes`, `MutableSpan.mutableBytes` and `OutputRawSpan`\'s generic `append()` are now `@unsafe`',
    'Padding bytes may be left uninitialized when a value is stored, so viewing them as raw bytes is unsafe. `bytes` is safe when `Element` has no internal or trailing padding. Corrects omissions in SE-0458, SE-0467 and SE-0485.',
    src=['cl'])
add('640-simple-protocols', R, 'new', 'Standard library', '`Equatable`, `Comparable`, `Hashable` and string conversion protocols accept noncopyable types',
    '`Equatable`, `Comparable`, `Hashable`, `CustomStringConvertible`, `CustomDebugStringConvertible`, `TextOutputStream` and `TextOutputStreamable` now refine `~Copyable` and `~Escapable`. `LosslessStringConvertible` refines `~Copyable`. `Optional` and `Result` conformances support such values too.',
    src=['blog', 'evo'], refs=['SE-0499'])
add('640-ref', R, 'new', 'Standard library', '`Ref` and `MutableRef` types give a storable borrow of one value',
    'A first-class container that lets you borrow or mutate one value at a time.', src=['blog'], refs=['SE-0519'])
add('640-optional-nc', R, 'new', 'Standard library', '`Optional` gains `ref`, `mutableRef` and `put()` for noncopyable values',
    'Lets you inspect or update what is inside an Optional without consuming it. `map`, `flatMap` and `unsafelyUnwrapped` are generalized. The Swift 6.4 post lists it; the Evolution dashboard shows it as accepted, not implemented.',
    src=['blog', 'evo'], refs=['SE-0532'])
add('640-uniquebox', R, 'new', 'Standard library', '`UniqueBox` uniquely owns a heap value without reference counting',
    'Works with noncopyable values.', src=['blog'], refs=['SE-0517'])
add('640-uniquearray', R, 'new', 'Standard library', '`UniqueArray` stores noncopyable elements in a growable buffer without copy-on-write',
    src=['blog'], refs=['SE-0527'])
add('640-iterable', R, 'new', 'Standard library', '`Iterable` protocol loops over elements by borrowing instead of copying',
    'Extends beyond what `Sequence` supports.', src=['blog'], refs=['SE-0516'])
add('640-temp-alloc', R, 'new', 'Standard library', '`withTemporaryAllocation` provides an automatically initialized scratch buffer',
    'Built on `OutputSpan` and `OutputRawSpan`, without unsafe APIs.', s=0, src=['blog'], refs=['SE-0524'])
add('640-rawspan-load', R, 'new', 'Standard library', 'Safe API to load and store bytes in `RawSpan` and its variants',
    'Replaces the unsafe-flagged functions.', s=0, src=['blog'], refs=['SE-0525'])
add('640-observation', R, 'new', 'Standard library', '`@Observable` types get fine-grained and continuous change notifications',
    src=['blog'], refs=['SE-0506'])
add('640-identical', R, 'new', 'Standard library', '`isTriviallyIdentical(to:)` quickly checks whether two values must be equal',
    'On `String`, `Substring`, `Array`, `ArraySlice`, `ContiguousArray`, `Dictionary`, `Set`, their views, and the unsafe buffer pointer types.',
    s=0, src=['evo'], refs=['SE-0494'])
add('640-hashable', R, 'new', 'Standard library', '`Dictionary.Keys`, `CollectionOfOne` and `EmptyCollection` conform to `Hashable`',
    s=0, src=['evo'], refs=['SE-0514'])
add('640-demangle', R, 'new', 'Standard library', '`demangle` functions in the `Runtime` module turn mangled symbols into readable names',
    s=0, src=['evo'], refs=['SE-0498'])
add('640-continuation', R, 'new', 'Concurrency', 'Noncopyable `Continuation` type makes resuming twice a compile-time error',
    'Dropping it without resuming is a guaranteed runtime trap. No allocations or atomic operations on the fast path.',
    src=['evo'], refs=['SE-0528'])
add('640-result-async', R, 'new', 'Concurrency', '`Result` gains an async `init(catching:)`', s=0, src=['evo'], refs=['SE-0530'])
add('640-executor-hash', R, 'new', 'Concurrency', '`UnownedTaskExecutor` conforms to `Hashable`', s=0, src=['evo'], refs=['SE-0523'])

# Libraries, testing, tooling
add('640-subprocess', R, 'new', 'Foundation', 'Subprocess reaches 1.0',
    'A cross-platform package for running and interacting with other programs, built on Swift concurrency.', src=['blog'])
add('640-progress', R, 'new', 'Foundation', '`ProgressManager` adds async/await support', s=0, src=['blog'], refs=['SF-0023'])
add('640-xctest-interop', R, 'new', 'Testing', '`XCTAssert` works in Swift Testing tests and `#expect` works in XCTests',
    'Eases migrating existing projects to Swift Testing.', src=['blog'], refs=['ST-0021'])
add('640-reflectable', R, 'new', 'Testing', '`CustomTestReflectable` customizes values shown in failed expectations',
    s=0, src=['blog'], refs=['ST-0022'])
add('640-repeat', R, 'new', 'Testing', '`swift test` repeats test cases with `--repeat-until` and `--maximum-repetitions`',
    '`--repeat-until pass` or `fail` repeats only the test cases that meet the condition, up to the maximum.',
    s=0, src=['spm', 'blog'], refs=['ST-0024'])
add('640-attach', R, 'new', 'Testing', 'Swift Testing records attachments that conform to `Transferable` on Apple platforms',
    s=0, src=['blog'], refs=['ST-0023'])
add('640-swift-build', R, 'changed', 'Package manager', 'Swift Build is now SwiftPM\'s default build system',
    'Build products go to a different location, so use `swift build --show-bin-path`. Each test target gets its own test runner. `--use-integrated-swift-driver` is deprecated and has no effect. Apple-platform resources follow the same rules as `xcodebuild`.',
    'If a package fails to build, fall back with `--build-system native`.', src=['spm', 'blog'])
add('640-static-stdlib', R, 'breaking', 'Package manager', '`--static-swift-stdlib` is an error on platforms that do not support it',
    'The native build system silently ignored the option on some platforms.', src=['spm'])
add('640-sbom', R, 'new', 'Package manager', 'SwiftPM generates SBOMs in SPDX or CycloneDX format', src=['blog', 'spm'], refs=['SE-0509'])
add('640-add-plugin', R, 'new', 'Package manager', '`swift package add-target-plugin` adds a plugin usage to a target from the command line',
    s=0, src=['evo'], refs=['SE-0511'])
add('640-test-debugger', R, 'new', 'Package manager', '`swift test --debugger` runs tests in an LLDB session', s=0, src=['spm'])
add('640-universal', R, 'new', 'Package manager', 'Swift Build builds universal binaries with repeated `--arch` options',
    'For example `swift build --arch arm64 --arch x86_64` when targeting Apple platforms.', s=0, src=['spm'])
add('640-mirrors', R, 'changed', 'Package manager', '`swift package config` writes `mirrors.json` in a deterministic order', s=0, src=['spm'])
add('640-debuginfo', R, 'changed', 'Debugger', 'LLDB imports Swift modules through precise dependency tracking in debug info',
    'Replaces ambiguous lookups by module name. Debug builds on Linux and Windows, and dSYM bundles on Darwin, shrink significantly because binary Swift modules are no longer embedded.',
    src=['blog'])
add('640-c-impl', R, 'new', 'Interop', '`@c` with `@implementation` implements a function from a C header in Swift',
    'Without `@implementation` the compiler emits the declaration into the generated header. `@c` functions can get safe wrappers, such as one that takes a `Span` instead of a pointer and count.',
    src=['blog'])
add('640-std-span', R, 'new', 'Interop', 'C++20 `std::span` bridges to and from Swift `Span`',
    'Pass a `Span` to a C++ API that expects a `std::span`, and receive one back as a `Span`, without manual conversion.', src=['blog'])
add('640-java', R, 'new', 'Interop', 'Swift/Java interop supports async and throwing functions in protocol and callback wrappers',
    'Also adds automatic `Runnable` mapping for closures, variadic parameter import and Java record types.', s=0, src=['blog'])
add('640-import-opaque', R, 'new', 'Interop', '`SwiftImportAs: opaque_pointer` API note always imports a C struct as `OpaquePointer`',
    'Unifies the imported pointer type when struct visibility differs, such as Android\'s `FILE` on API 23 versus 24 and later.',
    s=0, src=['cl'])
add('640-wasm', R, 'new', 'Platforms', 'Wasm SDK is available from swift.org, and JavaScriptKit bridging is up to 40 times faster',
    'Foundation also improves `FileManager` support on WASI.', s=0, src=['blog'])
add('640-android', R, 'changed', 'Platforms', 'Swift SDK for Android is built with LTS NDK 30',
    'Provides Android availability attributes in the runtime libraries and for your packages. Swift Build supports Android in SwiftPM, removing the need for a post-install script.',
    s=0, src=['blog'])
add('640-embedded', R, 'new', 'Platforms', 'Embedded Swift supports existential types and throwing any `Error`',
    'A new `EmbeddedRestrictions` warning group can be enabled for a whole target.', s=0, src=['blog'],
    code='.target(\n    name: "FirmwareCore",\n    swiftSettings: [\n        .treatWarning("EmbeddedRestrictions", as: .warning)\n    ]\n)')
add('640-vscode', R, 'new', 'Tooling', 'Swift VS Code extension is on the Open VSX Registry, with Swiftly integration',
    'Works in Cursor, Antigravity, Kiro and other editors besides VS Code.', s=0, src=['blog'])
add('640-docs', R, 'new', 'Tooling', 'Swift has a documentation site, and the standard library documentation content is open source',
    s=0, src=['blog'])

# Known issues in 6.4.0
add('640-k-sdkgen', R, 'known', 'Package manager', 'Swift Build fails to build projects with Linux SDKs generated by the SDK generator',
    'Listed in the 6.4 release notes. The GitHub issue was closed Aug 5, 2026, before 6.4.0 shipped.',
    'Fall back with `--build-system native`.', s=0, src=['spm'], refs=['spm#10006'])
add('640-k-importcheck', R, 'known', 'Package manager', '`--explicit-target-dependency-import-check` does not behave as expected with Swift Build',
    s=0, src=['spm'], refs=['spm#9620'])
add('640-k-java', R, 'known', 'Package manager', 'Projects that use swift-java and build tool plugins can fail to build',
    'Listed in the 6.4 release notes. The GitHub issue was closed Jun 2, 2026, before 6.4.0 shipped.',
    s=0, src=['spm'], refs=['spm#10060'])
add('640-k-static', R, 'known', 'Build system', '`swift build --static-swift-stdlib` fails to link code that uses Foundation on Linux',
    'Undefined references such as `swift_unum_open` at link time. Packages can work around it by adding the missing libraries as linker settings.',
    src=['static'], refs=['swift-build#1764'], res=2)
add('640-k-winarm', R, 'known', 'Platforms', '`swift-package.exe` in the Windows ARM64 +Asserts toolchain fails to start',
    'Windows reports that the `FoundationXML` assembly cannot be found. The +NoAsserts toolchain is not affected. A maintainer said it should be fixed in 6.4.1; no release note mentions it and the GitHub issue is open.',
    s=0, src=['winarm'], refs=['swift#92379'])
add('640-k-dse', R, 'known', 'Optimizer', 'Silent miscompile at `-O` and `-Osize`: a tuple returned from both arms of a `do`/`catch` in a task group child loses its first element',
    'Reported as reproducing on 6.3, 6.3.3, 6.4.0 and 6.4.3, and correct on 5.9 through 6.2.4. Caused by LLVM dead store elimination; fixed upstream in llvm/llvm-project#238017, in main and release/6.5.x. The reporter says the fix will not be in 6.4.x.',
    'Workarounds: use `try?` instead of `do`/`catch`, or return a small struct instead of a tuple. Neither is guaranteed.',
    src=['dse'], refs=['swift#94708'])

# ---------------------------------------------------------------- Swift 6.4.1 (non-Darwin)
R = 2
IN642 = 'Also in 6.4.2, matched by commit title.'
add('641-weak-self', R, 'fixed', 'Optimizer', 'SIL verification failure with multiple `[weak self]` closures at `-Osize` with cross-module optimization',
    IN642 + ' (swift#92708)', s=0, src=['641', 'cmp642'], refs=['swift#92707'])
add('641-alias', R, 'fixed', 'Optimizer', 'Alias analysis dropped writes to a local variable made through a pointer such as `MutableSpan`',
    'Miscompile in optimized builds. ' + IN642 + ' (swift#92632)', src=['641', 'cmp642'], refs=['swift#92631'])
add('641-licm', R, 'fixed', 'Optimizer', 'Release-mode compiler failure from loop-invariant code motion moving assignments incorrectly',
    'A forum post linked the change to a known `OrderedDictionary.values` miscompile in swift-collections. ' + IN642 + ' (swift#91509)',
    src=['641', 'dev641', 'cmp642'], refs=['swift#92506'])
add('641-backtrace', R, 'fixed', 'Platforms', 'Backtracer crashed on Linux when libc symbols were installed', 'DWARF parsing issues.',
    s=0, src=['641'], refs=['swift#92184'])
add('641-pubgrub', R, 'fixed', 'Package manager', 'Infinite loop in dependency resolution when repairing a decision node',
    s=0, src=['641'], refs=['spm#10487'])
add('641-traits', R, 'fixed', 'Package manager', 'Dependency resolution failures caused by incorrect handling of default package traits',
    src=['641'], refs=['spm#10577'])
add('641-privacy', R, 'changed', 'Package manager', 'An undeclared `PrivacyInfo.xcprivacy` is ignored when not targeting Apple platforms',
    s=0, src=['641'], refs=['spm#10580'])
add('641-autolink', R, 'fixed', 'Build system', 'Wrong Foundation autolink entries when statically linking the standard library',
    'Fixes swift-build#1764, where `--static-swift-stdlib` builds using Foundation failed to link.',
    src=['641'], refs=['swift-build#1772'], intro=1)
add('641-xmlnode', R, 'fixed', 'Foundation', '`XMLNode` name, `stringValue` and prefix for DTD and namespace nodes',
    s=0, src=['641'], refs=['corelibs-foundation#5545'])
add('641-keepalive', R, 'changed', 'Foundation', '`URLSession` no longer sets an explicit `Connection: keep-alive` header',
    s=0, src=['641'], refs=['corelibs-foundation#5551'])
add('641-repetition', R, 'fixed', 'Testing', 'Test repetition policies treated warnings and known issues as failures',
    s=0, src=['641'], refs=['swift-testing#1924'])
add('641-exit-float', R, 'new', 'Testing', 'Exit test captures support non-finite floating-point values',
    s=0, src=['641'], refs=['swift-testing#1842'])
add('641-win-installer', R, 'fixed', 'Platforms', 'Windows installer: Android SDK layout repaired and WiX `.wxs` fixed',
    s=0, src=['641'], refs=['installer-scripts#568', 'installer-scripts#571'])

# ---------------------------------------------------------------- Swift 6.4.2 (Xcode 27.2)
R = 3
add('642-cstruct', R, 'fixed', 'Optimizer', 'Miscompile of statically initialized arrays of imported C structs with trailing padding',
    'Optimized builds.', src=['642'], refs=['swift#91557'])
add('642-exclusivity', R, 'fixed', 'Optimizer', 'False runtime exclusivity violation in some cases involving `deinit`',
    src=['642'], refs=['swift#91820'])
add('642-simd', R, 'fixed', 'Compiler', 'Debug builds crashed in some async functions with large SIMD parameters such as `SIMD3<Double>`',
    src=['642'], refs=['llvm-project#14048'])
add('642-tasklocal', R, 'fixed', 'Compiler', '6.4 regression: `@TaskLocal` followed by another attribute', s=0, src=['642'], refs=['swift#93063'])
add('642-pcm', R, 'fixed', 'Compiler', 'Crash loading precompiled Clang modules with a missing directory', s=0, src=['642'], refs=['llvm-project#14045'])
add('642-distributed', R, 'fixed', 'Compiler', 'Compiler error for distributed `var` properties with exported symbol validation enabled',
    s=0, src=['642'], refs=['swift#91640'])
add('642-odi', R, 'fixed', 'Compiler', 'ABI issue for conformances of `@_originallyDefinedIn` types moved into their protocol\'s module',
    s=0, src=['642'], refs=['swift#92673'])
add('642-init-acc-unavail', R, 'breaking', 'Language', 'Computed properties with an `init` accessor and an initial value can no longer be marked unavailable',
    src=['642'], refs=['swift#91742'])
add('642-memberwise-unavail', R, 'breaking', 'Language', 'Structs with unavailable `init` accessors no longer get a synthesized memberwise initializer',
    src=['642'], refs=['swift#91748'])
add('642-appext', R, 'fixed', 'Compiler', '6.4 regression in availability checking for code unavailable in app extensions',
    s=0, src=['642'], refs=['swift#91750'])
add('642-odi-print', R, 'changed', 'Compiler', '`@_originallyDefinedIn` is always printed in swiftinterfaces', s=0, src=['642'], refs=['swift#92065'])
add('642-domain-macro', R, 'fixed', 'Compiler', 'Name collision involving availability domain macros', s=0, src=['642'], refs=['llvm-project#13986'])
add('642-define-avail', R, 'fixed', 'Compiler', '`-define-availability` could treat equal versions as different', s=0, src=['642'], refs=['llvm-project#13291'])
add('642-array-trap', R, 'changed', 'Standard library', '`Array.init(unsafeUninitializedCapacity:initializingWith:)` traps on an invalid count',
    'Previously undefined behavior. Also applies to `ContiguousArray`.', src=['642'], refs=['swift#91690'])
add('642-lldb-unused', R, 'fixed', 'Debugger', 'LLDB expressions failed when an unrelated variable was unavailable',
    src=['642'], refs=['llvm-project#13990'])
add('642-lldb-demangle', R, 'fixed', 'Debugger', 'Debugger crash on type names that cannot be demangled', s=0, src=['642'], refs=['llvm-project#14060'])
add('642-lldb-repl', R, 'fixed', 'Debugger', 'LLDB hang when a REPL expression hits a breakpoint', s=0, src=['642'], refs=['llvm-project#14452'])
add('642-lldb-memread', R, 'fixed', 'Debugger', 'Out-of-bounds write parsing MultiMemRead responses', 'Invalid responses now produce an error.',
    s=0, src=['642'], refs=['llvm-project#14374'])
add('642-lldb-dsc', R, 'fixed', 'Debugger', 'LLDB read unmapped memory when loading libraries from the dyld shared cache',
    s=0, src=['642'], refs=['llvm-project#14297'])
add('642-lldb-wasm', R, 'fixed', 'Debugger', 'Incorrect Wasm data segment names in LLDB when name entries are out of order',
    s=0, src=['642'], refs=['llvm-project#14389'])
add('642-lldb-stubs', R, 'fixed', 'Debugger', 'Stepping through lazy library stubs in binaries built for macOS 27 and later',
    src=['642'], refs=['llvm-project#14491'])
add('642-trait-cond', R, 'fixed', 'Package manager', 'Package traits enabled by other traits were sometimes not enabled',
    src=['642'], refs=['spm#10579'])
add('642-trait-warn', R, 'changed', 'Package manager', 'Enabling traits on a dependency that declares none warns instead of failing',
    src=['642'], refs=['spm#10584'])
add('642-registry-cache', R, 'fixed', 'Package manager', 'Packages from different registries shared a download cache',
    'Each registry\'s copy is now validated.', s=0, src=['642'], refs=['spm#10574'])
add('642-symlink', R, 'changed', 'Package manager', 'Faster handling of target directories that contain symlink cycles', s=0, src=['642'], refs=['spm#10462'])
add('642-dylib', R, 'fixed', 'Package manager', '6.4 regression: build error when two dynamic library products share a static library product',
    src=['642'], refs=['spm#10482'])
add('642-plugin-exec', R, 'fixed', 'Package manager', 'Executables used as plugin dependencies were not built in non-cross-compiling builds with Swift Build',
    s=0, src=['642'], refs=['spm#10452'])
add('642-trait-sendable', R, 'changed', 'Package manager', '`PackageDescription.Trait` is `Sendable`',
    'You can declare static trait variables in an extension of it.', s=0, src=['642'], refs=['spm#10453'])
add('642-xcframework', R, 'fixed', 'Build system', 'Multi-architecture XCFrameworks failed on Linux with "no library for this platform was found"',
    'Also fixes a case where the wrong architecture\'s slice could be chosen.', s=0, src=['642'], refs=['swift-build#1587'])
add('642-installapi', R, 'fixed', 'Build system', 'Framework builds re-ran InstallAPI unnecessarily during incremental builds',
    src=['642'], refs=['swift-build#1681', 'swift-build#1722', 'swift-build#1742'])
add('642-ast-path', R, 'fixed', 'Build system', 'Duplicate `-add_ast_path` linker arguments could exceed the command-line length limit',
    'Happened when linking many Swift libraries.', s=0, src=['642'], refs=['swift-build#1683'])
add('642-dyn-product', R, 'fixed', 'Build system', 'A dynamic package product could be diagnosed as a missing dependency',
    s=0, src=['642'], refs=['swift-build#1808'])
add('642-sandbox-scan', R, 'changed', 'Build system', 'Tasks that fail during setup skip an unnecessary sandbox log scan',
    s=0, src=['642'], refs=['swift-build#1691'])
add('642-hang', R, 'fixed', 'Build system', 'Swift Build hung on Windows and Linux when a process failed to launch',
    s=0, src=['642'], refs=['swift-build#1830'])
add('642-testing-embed', R, 'changed', 'Build system', 'Testing frameworks are no longer embedded into build products for the appropriate deployment target',
    s=0, src=['642'], refs=['swift-build#1718'])
add('642-codesign', R, 'fixed', 'Build system', 'Codesign failures when building inside a cloud-synced directory on macOS 14 and later',
    src=['642'], refs=['swift-build#1731'])
add('642-resetbytes', R, 'fixed', 'Foundation', '`Data.resetBytes(in:)` lacked a lower-bounds check', s=0, src=['642'], refs=['swift-foundation#2214'])
add('642-atomic-write', R, 'fixed', 'Foundation', '`Data.write(to:options: .atomic)` failed with a permissions error on some Linux file systems',
    s=0, src=['642'], refs=['swift-foundation#2240'])
add('642-date-nan', R, 'fixed', 'Foundation', '`Date` comparisons with `<=` and `>=` handle NaN correctly', s=0, src=['642'], refs=['swift-foundation#2230'])
add('642-xml-prefix', R, 'fixed', 'Foundation', 'Crash in `XMLNode` when a node name has no prefix',
    'Found with newer libxml2 on Windows.', s=0, src=['642'], refs=['corelibs-foundation#5546'])
add('642-testing-json', R, 'fixed', 'Testing', 'Incorrect event descriptions in Swift Testing\'s JSON output when a test runs multiple iterations',
    s=0, src=['642'], refs=['swift-testing#1935'])
add('642-regex', R, 'fixed', 'Standard library', 'Incorrect regex when RegexBuilder merged literals across nested regexes',
    s=0, src=['642'], refs=['string-processing#875'])
add('642-dispatch', R, 'fixed', 'Platforms', 'Linux crash in `_dispatch_event_loop_drain` for read sources on pipes',
    s=0, src=['642'], refs=['libdispatch#971'])

# ---------------------------------------------------------------- Swift 6.4.3 (non-Darwin)
R = 4
add('643-metadata-race', R, 'fixed', 'Compiler', 'Race when metadata is first instantiated by mangled name from several threads at once',
    'Also in 6.4.4, matched by commit title (swift#94256).', src=['643', 'cmp644'], refs=['swift#94257'])
add('643-dwz', R, 'fixed', 'Platforms', 'Backtracer crashed on Linux reading debug info compressed with dwz',
    s=0, src=['643'], refs=['swift#94013'])
add('643-symlink-win', R, 'fixed', 'Foundation', 'Integer underflow resolving symlinks on Windows', s=0, src=['643'], refs=['swift-foundation#2402'])
add('643-pipe-win', R, 'fixed', 'Foundation', '`Process.run()` on Windows leaked pipe handles into unrelated child processes',
    s=0, src=['643'], refs=['corelibs-foundation#5647'])
add('643-env', R, 'fixed', 'Testing', 'Environment variable lookup matched names that are a prefix of the requested name',
    s=0, src=['643'], refs=['swift-testing#2044'])

# ---------------------------------------------------------------- Swift 6.4.4 (Xcode 27.3)
R = 5
add('644-frozen-nil', R, 'fixed', 'Compiler', 'Under library evolution, a nil Optional of a small `@frozen` struct could come back as `.some`',
    'When returned from a class method or protocol requirement. A forum reply reports the original reproducer (swift#92338) still fails with Xcode 27.3\'s toolchain while passing on Linux with 6.4.4; unanswered in the thread.',
    src=['644'], refs=['swift#93521'])
add('644-atomic', R, 'fixed', 'Optimizer', 'Use-after-free copying a class reference out of a critical section unlocked by a releasing `Atomic` store',
    'Optimized builds.', src=['644'], refs=['swift#92756'])
add('644-runtime-layout', R, 'fixed', 'Compiler', 'Memory corruption for classes whose layout is computed at runtime',
    'Such as classes with a stored property of a resilient type from another module.', src=['644'], refs=['swift#93870'])
add('644-try-string', R, 'fixed', 'Optimizer', 'Use-after-free returning a `String` field of a value obtained with `try?` from a throwing getter',
    'Optimized builds.', src=['644'], refs=['swift#93033'])
add('644-span', R, 'fixed', 'Optimizer', 'Miscompiles involving `Span`, `MutableSpan` and other lifetime-dependent types',
    'Optimized builds.', src=['644'], refs=['swift#93213'])
add('644-nc-deinit', R, 'fixed', 'Compiler', 'A noncopyable value\'s `deinit` was not called when accessed through a force-unwrapped Optional',
    src=['644'], refs=['swift#92796'])
add('644-yield', R, 'fixed', 'Compiler', 'Memory corruption when a yielding accessor yields a value, such as a `MutableSpan`, from another accessor',
    src=['644'], refs=['swift#93491'])
add('644-prespec', R, 'fixed', 'Optimizer', 'A struct wrapping a single class reference could use code specialized for class types',
    'Also an Optional class reference.', src=['644'], refs=['swift#93460'])
add('644-misc-miscompile', R, 'fixed', 'Optimizer', 'Miscompiles in optimized builds that could cause runtime crashes or incorrect results',
    src=['644'], refs=['swift#92768', 'swift#92770', 'swift#92771', 'swift#92797', 'swift#93495'])
add('644-crashes', R, 'fixed', 'Optimizer', 'Compiler crashes in optimized builds, including one hit building swift-nio-quic',
    s=0, src=['644'], refs=['swift#92230', 'swift#92423', 'swift#92973', 'swift#93913'])
add('644-keypath', R, 'fixed', 'Compiler', 'Memory corruption using key paths with generic substitutions and captured arguments',
    src=['644'], refs=['swift#92349'])
add('644-nc-import', R, 'fixed', 'Compiler', 'Compiler crash and linker errors when a client module destroys a noncopyable struct from another module',
    s=0, src=['644'], refs=['swift#92804'])
add('644-weak-nc', R, 'fixed', 'Compiler', 'Compiler crash on weak or unowned fields of noncopyable generic classes when targeting older OS versions',
    s=0, src=['644'], refs=['swift#92441'])
add('644-use-consume', R, 'changed', 'Diagnostics', 'Using and consuming a noncopyable value in the same call is now diagnosed',
    'It previously crashed the compiler.', s=0, src=['644'], refs=['swift#91544'])
add('644-forin', R, 'fixed', 'Compiler', 'Compiler crash diagnosing a for-in loop over a type whose `Sequence` conformance is unavailable',
    s=0, src=['644'], refs=['swift#93260'])
add('644-init-acc-link', R, 'fixed', 'Compiler', 'Linker error when an initializer in another file initializes a property subsumed by an `init` accessor',
    s=0, src=['644'], refs=['swift#92117'])
add('644-mutate', R, 'fixed', 'Compiler', '`mutate` accessors rejected a returned projection such as `&_storage[i]`',
    s=0, src=['644'], refs=['swift#92823'])
add('644-resource-dir', R, 'fixed', 'Compiler', 'Relative `-resource-dir` and `-sdk` paths were resolved incorrectly', s=0, src=['644'], refs=['swift#93050'])
add('644-dwarf5', R, 'fixed', 'Compiler', 'Large compile-time memory regression with DWARF 5 debug info in code that uses macros',
    src=['644'], refs=['swift#93759'])
add('644-catch-step', R, 'fixed', 'Debugger', 'Debugger stopped in a `catch` block when stepping over a `try` that did not throw',
    src=['644'], refs=['swift#92766'])
add('644-repro', R, 'fixed', 'Compiler', 'Optimized builds using `withoutActuallyEscaping` were not reproducible', s=0, src=['644'], refs=['swift#92802'])
add('644-backdeploy', R, 'fixed', 'Concurrency', 'Launch crashes back-deploying code that uses 6.4 borrowing or task cancellation shield runtime functions',
    'Affected older OS versions.', src=['644'], refs=['swift#92621', 'swift#93651'])
add('644-avail-repeat', R, 'fixed', 'Compiler', 'Invalid swiftinterfaces from repeated `@available` attributes for the same platform',
    s=0, src=['644'], refs=['swift#93850'])
add('644-custom-domain', R, 'fixed', 'Compiler', 'Code was emitted for declarations unavailable due to custom availability domains',
    'Experimental feature.', s=0, src=['644'], refs=['swift#93753'])
add('644-nonsending', R, 'fixed', 'Concurrency', '6.4 regression: actor-isolated closures passed to `nonisolated(nonsending)` functions could keep running on the wrong executor',
    'Optimized builds.', src=['644'], refs=['swift#93358'])
add('644-async-iter', R, 'fixed', 'Concurrency', 'Launch failure on OSes with the Swift 6.0 runtime for async iterators that implement only `next(isolation:)`',
    src=['644'], refs=['swift#93683'])
add('644-cxx-template', R, 'fixed', 'Interop', 'Occasional compiler crashes generating code for C++ templates', s=0, src=['644'], refs=['swift#93969'])
add('644-cxxshim', R, 'fixed', 'Interop', 'Spurious, unsuppressible "libcxxshim.modulemap will be ignored" warnings', src=['644'], refs=['swift#93968'])
add('644-symbolgraph', R, 'fixed', 'Interop', '`swift-symbolgraph-extract` failed on Linux for modules that use C++ interop', s=0, src=['644'], refs=['swift#93871'])
add('644-lldb-bp', R, 'fixed', 'Debugger', 'LLDB crash running a breakpoint command without a target loaded', s=0, src=['644'], refs=['llvm-project#14809'])
add('644-lldb-ext', R, 'fixed', 'Debugger', 'LLDB crash evaluating expressions in a method of a constrained extension', src=['644'], refs=['llvm-project#14901'])
add('644-lldb-generic', R, 'fixed', 'Debugger', 'LLDB crash using an expression result whose type refers to the frame\'s generic parameters',
    s=0, src=['644'], refs=['llvm-project#14933'])
add('644-lldb-objc', R, 'fixed', 'Debugger', 'LLDB crash evaluating Swift expressions before the Objective-C runtime is loaded', s=0, src=['644'], refs=['llvm-project#14674'])
add('644-lldb-ctypes', R, 'fixed', 'Debugger', 'Potential LLDB crash inspecting Swift values that contain imported C types', s=0, src=['644'], refs=['llvm-project#14655'])
add('644-lldb-private', R, 'fixed', 'Debugger', 'LLDB showed incorrect fields for private types in libraries from the dyld shared cache',
    s=0, src=['644'], refs=['llvm-project#14683'])
add('644-lldb-override', R, 'fixed', 'Debugger', 'Stepping into a Swift override from Objective-C', s=0, src=['644'], refs=['llvm-project#14889'])
add('644-trait-exhaust', R, 'fixed', 'Package manager', '"exhausted attempts to resolve the dependencies graph" errors for dependencies guarded by traits',
    src=['644'], refs=['spm#10754', 'spm#10755'])
add('644-exact-loop', R, 'fixed', 'Package manager', 'Infinite loop in dependency resolution involving exact version requirements', src=['644'], refs=['spm#10726'])
add('644-retry', R, 'changed', 'Package manager', 'Package fetching retries transient network failures',
    'Such as timeouts, dropped connections and DNS failures, including for package registries.', src=['644'], refs=['spm#10668'])
add('644-platform-cond', R, 'fixed', 'Package manager', 'Platform conditions were not respected for transitive dependencies when linking products',
    src=['644'], refs=['spm#10556'])
add('644-coverage', R, 'fixed', 'Package manager', 'Code coverage export kept only the last test product\'s data in packages with several',
    s=0, src=['644'], refs=['spm#10725'])
add('644-arch', R, 'fixed', 'Package manager', '`--arch` built module-only slices for architectures that were not requested', s=0, src=['644'], refs=['spm#10610'])
add('644-swift-exec', R, 'fixed', 'Package manager', '`SWIFT_EXEC` and `CC` overrides were sometimes ignored when building with Swift Build',
    s=0, src=['644'], refs=['spm#10599'])
add('644-graph-twice', R, 'changed', 'Package manager', 'Builds no longer resolve the package graph twice', s=0, src=['644'], refs=['spm#10634'])
add('644-names', R, 'breaking', 'Package manager', 'Target and product names `.` and `..`, or names with path separators, are rejected',
    src=['644'], refs=['spm#10762'])
add('644-registry-key', R, 'fixed', 'Package manager', 'Registry download caching could share a cache entry between different packages',
    s=0, src=['644'], refs=['spm#10769'])
add('644-clt-rebuild', R, 'fixed', 'Build system', 'Unnecessary rebuilds with the Command Line Tools from nondeterministic toolchain selection',
    s=0, src=['644'], refs=['swift-build#1872'])
add('644-scanner-diags', R, 'fixed', 'Build system', 'Missing serialized diagnostics from the dependency scanner on non-Apple platforms',
    s=0, src=['644'], refs=['swift-build#1914'])
add('644-wasm-link', R, 'fixed', 'Build system', 'Linker issues targeting WebAssembly without WASI and other bare-metal platforms',
    s=0, src=['644'], refs=['swift-build#1762', 'installer-scripts#576'])
add('644-previews', R, 'fixed', 'Build system', 'Previews failed for Swift packages whose sources live under a symlinked directory',
    src=['644'], refs=['swift-build#1728'])
add('644-bitcode-strip', R, 'fixed', 'Build system', 'Build failures when no `bitcode_strip` tool is available', s=0, src=['644'], refs=['swift-build#1797'])
add('644-module-only', R, 'new', 'Build system', '`SWIFT_DISABLE_MODULE_ONLY_ARCHS` opts out of building module-only architectures',
    s=0, src=['644'], refs=['swift-build#1803'])
add('644-calendar', R, 'fixed', 'Foundation', 'Crash in `Calendar` date arithmetic when passed an invalid date', s=0, src=['644'], refs=['swift-foundation#2265'])
add('644-proc-read', R, 'fixed', 'Foundation', '`Data(contentsOf:)` and related APIs truncated files such as `/proc/self/maps` on Linux and Android',
    'Also `String(contentsOfFile:)` and `FileManager.contents(atPath:)`, which also leaked memory on empty reads.',
    s=0, src=['644'], refs=['swift-foundation#2311'])
add('644-atomic-tmp', R, 'fixed', 'Foundation', 'Atomic writes on Darwin left unreadable temporary files if the process was terminated mid-write',
    s=0, src=['644'], refs=['swift-foundation#2295'])
add('644-json', R, 'changed', 'Foundation', '`JSONEncoder` is faster and uses less peak memory',
    src=['644'], refs=['swift-foundation#2302', 'swift-foundation#2303', 'swift-foundation#2316', 'swift-foundation#2331', 'swift-foundation#2342'])
add('644-charset', R, 'fixed', 'Foundation', '`CharacterSet.illegalCharacters` lacked unassigned code points in planes 4 through 13',
    s=0, src=['644'], refs=['swift-foundation#2292'])
add('644-urlprotocol-chunk', R, 'fixed', 'Foundation', '`URLSession` returned only the final chunk of an incrementally delivered body from a custom `URLProtocol`',
    s=0, src=['644'], refs=['corelibs-foundation#5593'])
add('644-cookies', R, 'fixed', 'Foundation', 'Cookies from a redirect response were dropped when a delegate handled the redirect',
    s=0, src=['644'], refs=['corelibs-foundation#5576'])
add('644-urlprotocol-props', R, 'fixed', 'Foundation', '`URLProtocol` properties were lost when copying a mutable request', s=0, src=['644'], refs=['corelibs-foundation#5574'])
add('644-xmldoc', R, 'fixed', 'Foundation', 'Crash initializing an `XMLDocument` on Linux', s=0, src=['644'], refs=['corelibs-foundation#5559'])
add('644-expect', R, 'fixed', 'Testing', '`#expect()` reported incorrect values for some failed expectations, including negated expressions',
    src=['644'], refs=['swift-testing#1981', 'swift-testing#1982'])
add('644-regex-case', R, 'fixed', 'Standard library', 'Regex: incorrect results in some case-insensitive ASCII matches', s=0, src=['644'], refs=['string-processing#909'])
add('644-regex-quant', R, 'fixed', 'Standard library', 'Regex: incorrect matches from a quantifier optimization', s=0, src=['644'], refs=['string-processing#913'])
add('644-regex-substr', R, 'fixed', 'Standard library', 'Regex: matching literals at the end of a substring whose end index falls within a character',
    s=0, src=['644'], refs=['string-processing#914'])
add('644-regex-stack', R, 'fixed', 'Standard library', 'Regex: stack overflow with deeply nested custom character classes', s=0, src=['644'], refs=['string-processing#915'])
add('644-win-string', R, 'fixed', 'Platforms', 'Crash in `String` handling on Windows', s=0, src=['644'], refs=['swift#94140'])
add('644-win-runtime', R, 'fixed', 'Platforms', 'Importing the `Runtime` module failed on Windows, including in the REPL', s=0, src=['644'], refs=['swift#93224'])
add('644-android-static', R, 'fixed', 'Platforms', 'Android: link and load failures for code using concurrency with `-static-stdlib`', s=0, src=['644'], refs=['swift#94120'])
add('644-android-sdk', R, 'fixed', 'Platforms', 'Swift SDK for Android installer lacked static shims and libdispatch for some architectures',
    s=0, src=['644'], refs=['installer-scripts#578', 'installer-scripts#579'])

# ---------------------------------------------------------------- checks
ids = [x['id'] for x in items]
assert len(ids) == len(set(ids)), 'duplicate ids'
for x in items:
    assert 1 <= x['r'] <= 5 and x['k'] in ('new', 'breaking', 'known', 'changed', 'fixed')
    t = ''.join(s['t'] for s in x['ts'])
    assert not t.endswith('.'), x['id']
    assert x['src'], x['id']

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', encoding='utf-8') as fh:
    json.dump({'releases': RELEASES, 'items': items}, fh, ensure_ascii=False, indent=1)

counts = {}
for x in items:
    counts.setdefault(RELEASES[x['r']]['v'], {}).setdefault(x['k'], 0)
    counts[RELEASES[x['r']]['v']][x['k']] += 1
print(len(items), 'items ->', os.path.normpath(OUT))
for v, c in counts.items():
    print(' ', v, c)
