from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong():
    q = LinkedQueue()
    try:
        q.dequeue()
    except IndexError as e:
        assert str(e) == 'hàng đợi rỗng'
    else:
        assert False


def test_queue_them_lai():
    q = LinkedQueue()
    q.enqueue('A')
    assert q.dequeue() == 'A'
    assert q.head is q.tail is None and q.size() == 0
    q.enqueue('B')
    assert q.peek() == 'B' and q.head is q.tail


def test_roi_hang():
    q = LinkedQueue()
    for x in 'ABCA':
        q.enqueue(x)
    assert q.roi_hang('A') and q.to_list() == ['B','C','A']
    assert q.roi_hang('C') and q.size() == 2
    assert q.roi_hang('A') and q.tail.value == 'B'
    assert not q.roi_hang('X')
    assert q.roi_hang('B') and q.head is q.tail is None and q.size() == 0


def test_stack_rong():
    s = LinkedStack()
    for f in (s.pop, s.peek):
        try:
            f()
        except IndexError as e:
            assert str(e) == 'ngăn xếp rỗng'
        else:
            assert False


def test_stack_clear():
    s = LinkedStack()
    s.push(1)
    s.push(2)
    assert s.peek() == 2 and s.size() == 2
    assert s.pop() == 2
    s.clear()
    assert s.is_empty() and s.size() == 0
    s.push(3)
    assert s.pop() == 3


def test_lich_vi_tri():
    l = LichSac()
    for x in 'ABC':
        l.dat_lich(x)
    assert l.huy_lich('B')
    assert l.hoan_tac() == 'B' and l.ds_lich == ['A','B','C']
    assert l.lam_lai() == 'B' and l.ds_lich == ['A','C']


def test_lich_redo():
    l = LichSac()
    assert l.hoan_tac() is None
    l.dat_lich('A')
    l.hoan_tac()
    assert not l.huy_lich('X')
    assert l.lam_lai() == 'A'
    l.hoan_tac()
    l.dat_lich('B')
    assert l.lam_lai() is None
    try:
        l.dat_lich('B')
    except ValueError as e:
        assert str(e) == 'Xe đã có lịch sạc'
    else:
        assert False
