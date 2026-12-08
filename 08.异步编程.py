"""
1.当程序遇到I/O等待时,能够挂起当前任务,并切换执行其他任务.并在合适的时机,恢复挂起的任务,继续完成后续的操作.
  python内置的asyncio模块,就是实现异步编程的工具.内部的事件循环,能够管理多个任务,并根据任务的状态,自动切换执行.
2.它的工作流程:
    1.首先,创建一个事件循环
    2.然后,将需要执行的任务注册到事件循环中
    3.最后,启动事件循环,开始调度和执行各个任务
3.需要注意的是，为了让事件循环正确地识别和调度任务，我们需要遵循以下两个规则：
    1.任务函数定义时，需要使用 async def 定义，表示这是一个异步函数，是需要交给事件循环管理的
    2.在任务函数内部，当遇到需要等待其他异步操作的地方，需要使用 await。这就告诉事件循环：此处可以挂起当前任务，等异步操作完成后再恢复执行。
      这样可以避免程序在等待期间白白占用资源，从而提升整体效率。
"""
import time
import asyncio

async def task1():
    print("task1 开始")
    # await 后面的对象需要是一个使用 async def 定义对象
    # await time.sleep(5) # 模拟一个耗时 5秒 的 I/O 操作
    # time.sleep 需要替换为 async def 定义版本的 sleep 函数
    await asyncio.sleep(5)
    print("task1 结束")
    return 10

async def task2():
    print("task2 开始")
    await asyncio.sleep(3) # 模拟一个耗时 3秒 的 I/O 操作
    print("task2 结束")
    return 20

async def main():
    print("main 开始")
    # #获得事件循环
    # event_loop = asyncio.get_running_loop()
    # #手动注册任务
    # t1 = asyncio.create_task(task1())
    # t2 = asyncio.create_task(task2())
    # #等待 t1 任务执行结束,并且获得t1 任务的执行结果
    # result1 = await t1
    # print("任务1的结果:", result1)
    # result2 = await t2
    # print("任务2的结果:", result2)

    #asyncio.gather() 自动获得事件循环,自动注册任务,并等待所有任务执行结束
    result = await asyncio.gather(task1(), task2())
    print(result)

    print("main 结束")

if __name__ == '__main__':
    start = time.time()
    #asyncio.run() 在后台自动帮你做了三件事：
        #1.创建一个新的事件循环
        #2.运行 main() 直到完成
        #3.清理关闭事件循环，释放资源
    asyncio.run(main())
    print("耗时:", time.time() - start)
